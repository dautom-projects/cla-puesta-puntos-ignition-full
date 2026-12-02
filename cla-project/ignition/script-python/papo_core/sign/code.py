"""
papo_core.sign

Supervisor signature logic for PAPO forms.
Handles direct signing, authentication popup flow, and
IP validation by role.

Version: 1.5.0

Changelog:
	2026-12-02 | William M. | v1.5.0 - Added autoReviewOpenForms (Gateway Timer every 5 min): marks as reviewed the
		forms with no supervisor signature 3 h after their Inicio, replacing the "NA" signature of Page/Gestion
	2026-10-29 | William M. | v1.4.1 - signSupervisor saves every role of the signer as a list (str() of the session's
		Java array saved "<ArrayWrapper>: [...]" as text)
	2026-10-29 | William M. | v1.4.0 - _insertSignature saves the gateway time (system.date.now) instead of the
		SQL Server CURRENT_TIMESTAMP, like the rest of the cycle (the develop server runs in UTC, 5 h ahead)
	2026-10-28 | William M. | v1.3.0 - autoCloseOpenForms: excludes by the form's NodeID (Granja de acidos and
		Metalurgia with their lines and cells; it compared WorkstationNodeID), also closes cycles whose last row
		is the supervisor "Revisado", closes only cycles started before the current shift (a form opened in the
		10-minute grace is not closed), the comment carries the shift of the closed cycle and the closure is
		signed by the operator who saved the last form of the cycle (not the supervisor row)
	2026-10-28 | William M. | v1.2.1 - autoCloseOpenForms takes the shift and time in plant local time
		(papo_core.ui.getShift and java.util.Calendar) instead of system.date.getHour24
	2026-07-30 | William M. | v1.2.0 - Added signSupervisorFromSelection for
		management/audit tables (e.g. Gestion) that sign a selected
		registerhistory row instead of the PAPO's own form view
	2026-07-23 | William M. | v1.1.1 - Fix autoCloseOpenForms picking a stale
		row when RegisterCode repeats for the same PapoID/WorkstationNodeID
		(pre-existing historical duplicates); added Timestamp/ID tiebreak
	2026-07-23 | William M. | v1.1.0 - Added autoCloseOpenForms for
		Gateway-driven shift-end auto-close of forms left "En proceso"
	2026-07-06 | William | v1.0.0 - Initial Project Library version
"""

ALLOWED_ROLES = {"INTEGRADOR", "Administrator", "Supervisor_PAPO"}
IP_EXEMPT_ROLES = {"INTEGRADOR", "Administrator"}

# Nodes excluded from shift-end auto-close (forms that intentionally span shifts), with their lines and cells
AUTO_CLOSE_EXCLUDED_ROOTS = (29, 4)  # Granja de acidos (line), Metalurgia (area)

# Automatic review: minutes after the cycle's last Inicio without a supervisor signature, rows read, user sources
# of the supervisor in charge (the same people as the supervisor dropdown) and the user when the Inicio names none
AUTO_REVIEW_MINUTES = 180
AUTO_REVIEW_WINDOW_HOURS = 48
AUTO_REVIEW_USER_SOURCES = ("ClariosAD", "papo_db_users")
AUTO_REVIEW_NO_SUPERVISOR = "Sin supervisor"


# ==================== INTERNAL HELPERS ====================

def _normalizeIp(ip):
	"""Normalize IPv6-mapped addresses to IPv4."""
	if ip and ip.startswith("::ffff:"):
		return ip.split(":")[-1]
	return (ip or "").strip()


def _getClientIp(session):
	"""Get the current session's client IP address."""
	sessionId = session.props.id
	sessionInfoList = system.perspective.getSessionInfo()
	sessionInfo = next((s for s in sessionInfoList if s.get("id") == sessionId), {})
	return _normalizeIp(sessionInfo.get("clientAddress", ""))


def _validateWorkstationIp(session, allowedIp):
	"""Return True if the client IP matches the allowed workstation IP."""
	clientIp = _getClientIp(session)
	return clientIp == str(allowedIp).strip()


def _shiftStart(date):
	"""Start of the plant shift that contains date (T1 22:00, T2 06:00, T3 14:00), in America/Bogota."""
	from java.util import Calendar, TimeZone
	cal = Calendar.getInstance(TimeZone.getTimeZone("America/Bogota"))
	cal.setTime(date)
	hour = cal.get(Calendar.HOUR_OF_DAY)
	if hour >= 22:
		startHour = 22
	elif hour < 6:
		startHour = 22
		cal.add(Calendar.DAY_OF_MONTH, -1)
	elif hour < 14:
		startHour = 6
	else:
		startHour = 14
	cal.set(Calendar.HOUR_OF_DAY, startHour)
	cal.set(Calendar.MINUTE, 0)
	cal.set(Calendar.SECOND, 0)
	cal.set(Calendar.MILLISECOND, 0)
	return cal.getTime()


def _insertSignature(dbConnection, dataAnswerStr, papoId, userName, workstationNodeId, nodeId, workstationId, registerCode):
	"""Insert a supervisor signature record (type 10, Revisado) with the gateway time."""
	sql = """
		INSERT INTO registerhistory
		(Timestamp, DataAnswer, Status, PapoID, RegisterTypeID, [User],
		 WorkstationNodeID, NodeID, WorkstationID, RegisterCode)
		VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
	"""
	args = [
		system.date.now(), dataAnswerStr, "Revisado", papoId, 10, userName,
		workstationNodeId, nodeId, workstationId, registerCode
	]
	system.db.runPrepUpdate(sql, args, dbConnection)


# ==================== PUBLIC FUNCTIONS ====================

def supervisorOpt(root):
	"""
	Get list of supervisor full names for dropdown population.

	Filters users with the Supervisor_PAPO role and returns their
	full names (firstName + lastName), sorted alphabetically.

	Args:
		root (Component): The root component (for session access)

	Returns:
		list: Sorted list of supervisor full names
	"""
	logger = system.util.getLogger("papo_core.sign")

	try:
		targetRole = "Supervisor_PAPO"
		userSource = root.session.custom.userSource

		allUsers = system.user.getUsers(userSource)
		supervisorList = []

		for user in allUsers:
			username = user.get("Username")
			userRoles = user.getRoles()

			if targetRole in userRoles:
				firstName = user.get("FirstName")
				lastName = user.get("LastName")

				if firstName and lastName:
					fullName = "{} {}".format(firstName, lastName)
				elif firstName:
					fullName = firstName
				elif lastName:
					fullName = lastName
				else:
					fullName = username

				supervisorList.append(fullName)

		supervisorList.sort()
		return supervisorList

	except Exception as e:
		logger.error("Error populating supervisor dropdown: " + str(e))
		return []


def signOperator(root):
	"""
	Finalize current form cycle and create next Idle record.

	Inserts operator signature (type 10, Finalizado) + new Idle
	(type 12, RegisterCode + 1, Sin Iniciar) to start next cycle.

	Args:
		root (Component): The root component

	Returns:
		None
	"""
	try:
		dbConnection = root.view.custom.dbConnection
		ref = str(getattr(root.view.custom, "referencePapo", "papo_core.sign"))
		logger = system.util.getLogger(ref)
		papoID = root.view.params.papoID
		user = root.session.props.auth.user.userName
		workstationNodeID = root.view.params.workstationnodeID
		workstationID = root.view.params.workstationID
		nodeID = root.view.params.nodeID
		now = system.date.now()

		# Get current RegisterCode (highest, not most recent by time)
		queryLastCode = """
			SELECT TOP 1 RegisterCode
			FROM registerhistory
			WHERE WorkstationNodeID = ? AND PapoID = ?
			ORDER BY RegisterCode DESC
		"""
		result = system.db.runPrepQuery(queryLastCode, [workstationNodeID, papoID], dbConnection)
		regCode = result.getValueAt(0, 0) if result.getRowCount() > 0 else 0
		if regCode is None:
			regCode = 0

		def insertRecord(registerTypeID, answerJson, registerCode, status):
			"""Insert a single record into registerhistory."""
			insertSql = """
				INSERT INTO registerhistory (
					[Timestamp], DataAnswer, Status, PapoID, RegisterTypeID,
					[User], WorkstationNodeID, NodeID, WorkstationID, RegisterCode
				)
				VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
			"""
			params = [
				now, answerJson, status, papoID, registerTypeID,
				user, workstationNodeID, nodeID, workstationID, registerCode
			]
			system.db.runPrepUpdate(insertSql, params, dbConnection)

		# Sign (Finalizado) + new Idle (Sin Iniciar)
		regPayload = root.view.custom.sign
		insertRecord(10, system.util.jsonEncode(regPayload), regCode, "Finalizado")
		insertRecord(12, "{}", regCode + 1, "Sin Iniciar")

		# UI refresh
		system.perspective.sendMessage("refreshPeriodic", {"min": 0}, scope="session")
		system.perspective.sendMessage("refreshPreviewTable", payload=[], scope="session")

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in operator signature: " + str(e))


def requestSupervisorAuth(button):
	"""
	Entry point for the Firma Supervisor button.

	Validates status, then either signs directly (if current user
	has a supervisor role) or opens the authentication popup.
	IP is validated only for Supervisor_PAPO on direct signing.

	Args:
		button (Component): The Firma Supervisor button component

	Returns:
		None
	"""
	try:
		dbConnection = button.view.custom.dbConnection
		ref = str(getattr(button.view.custom, "referencePapo", "papo_core.sign"))
		logger = system.util.getLogger(ref)
		papoId = button.view.params.papoID
		nodeId = button.view.params.nodeID
		workstationId = button.view.params.workstationID
		workstationNodeId = button.view.params.workstationnodeID

		# Get current status, register code and allowed IP
		statusQuery = """
			SELECT TOP (1) rh.[Status], rh.RegisterCode, ws.IpAddress
			FROM registerhistory rh
			JOIN workstation ws ON ws.ID = rh.WorkstationID
			WHERE rh.WorkstationNodeID = ? AND rh.PapoID = ?
			ORDER BY rh.RegisterCode DESC, rh.[Timestamp] DESC
		"""
		statusResult = system.db.runPrepQuery(statusQuery, [workstationNodeId, papoId], dbConnection)

		if statusResult.getRowCount() == 0:
			alerts.noValidOption('No se encontro registro para este formulario')
			return

		currentStatus = statusResult.getValueAt(0, "Status")
		registerCode = statusResult.getValueAt(0, "RegisterCode")
		allowedIp = str(statusResult.getValueAt(0, "IpAddress")).strip()

		# Validate form not already signed
		if currentStatus in ('Revisado', 'Finalizado'):
			alerts.noValidOption('El formulario ya esta firmado')
			return

		# Check current user roles
		currentUserRoles = set(button.session.props.auth.user.roles)
		currentRolesUpper = set([r.upper() for r in currentUserRoles])
		allowedRolesUpper = set([r.upper() for r in ALLOWED_ROLES])
		hasRequiredRole = bool(currentRolesUpper & allowedRolesUpper)

		if hasRequiredRole:
			# Direct sign - validate IP only for Supervisor_PAPO
			isIpExempt = bool(currentUserRoles & IP_EXEMPT_ROLES)

			if not isIpExempt:
				if not _validateWorkstationIp(button.session, allowedIp):
					alerts.noValidOption('No se encuentra en la estacion de trabajo correspondiente para firmar este formulario')
					return

			alerts.showAlert(
				state="warning",
				title="Firmar PAPO",
				message="Esta seguro de que desea firmar el puesta a punto?",
				btnTextPrimary="Si",
				btnTextSecondary="No",
				btnActionPrimary="signSuper"
			)
		else:
			# Open authentication popup
			payload = {
				"papoId": papoId,
				"nodeId": nodeId,
				"registerCode": registerCode,
				"workstationNodeId": workstationNodeId,
				"workstationId": workstationId,
				"dbConnection": dbConnection,
				"pageId": button.page.id,
				"reference": button.view.custom.referencePapo
			}
			system.perspective.openPopup(
				id="supervisorAuthPopup",
				view="Page/PopUps/Authenticator",
				params=payload,
				showCloseIcon=False,
				draggable=False,
				modal=True,
				overlayDismiss=False,
				position={'position': 'center'}
			)

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in supervisor signature flow: " + str(e))


def signSupervisor(root):
	"""
	Execute direct supervisor signature (current logged-in user).

	Args:
		root (Component): The root component

	Returns:
		None
	"""
	try:
		papoId = root.view.params.papoID
		reference = root.view.custom.referencePapo
		logger = system.util.getLogger(reference)
		nodeId = root.view.params.nodeID
		registerCode = root.view.custom.registerCode
		workstationNodeId = root.view.params.workstationnodeID
		workstationId = root.view.params.workstationID
		dbConnection = root.view.custom.dbConnection

		userName = root.view.custom.sign.user
		roleList = root.view.custom.sign.role
		name = root.view.custom.sign.name
		lastname = root.view.custom.sign.lastname

		# Every role of the signer as a list, like Gestion and the popup (the session gives a Java array)
		roles = [roleList] if hasattr(roleList, "strip") else [str(r) for r in (roleList or [])]
		nameStr = str(name) if name is not None else ''
		lastnameStr = str(lastname) if lastname is not None else ''

		dataAnswer = {
			"user": userName,
			"role": roles,
			"name": nameStr,
			"lastname": lastnameStr
		}
		dataAnswerStr = system.util.jsonEncode(dataAnswer)

		_insertSignature(dbConnection, dataAnswerStr, papoId, userName,
		                 workstationNodeId, nodeId, workstationId, registerCode)

		fullName = (nameStr + ' ' + lastnameStr).strip() or userName
		alerts.actionSuccess(
			title='Firma Exitosa',
			message='El formulario ' + str(reference) + ' ha sido firmado correctamente por ' + fullName
		)

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in supervisor sign: " + str(e))


def signSupervisorFromSelection(root):
	"""
	Sign the currently selected row from a PAPO management table.

	Inserts a supervisor signature (type 10, Revisado) for the row
	selected in a Table component (root.view.custom.selection), using
	the logged-in user's identity. Meant for management/audit views
	(e.g. Gestion) where the user reviews a historical row instead of
	working inside the PAPO's own form view.

	Args:
		root (Component): The root component

	Returns:
		None
	"""
	try:
		dbConnection = root.view.custom.dbConnection
		selection = root.view.custom.selection

		papoId = selection.PapoID
		nodeId = selection.NodeID
		registerCode = selection.RegisterCode
		workstationNodeId = selection.WorkstationNodeID
		workstationId = selection.WorkstationID

		userName = root.session.props.auth.user.userName
		firstName = root.session.props.auth.user.firstName
		lastName = root.session.props.auth.user.lastName
		roles = root.session.props.auth.user.roles

		dataAnswer = {
			"user": userName,
			"role": list(roles),
			"name": firstName,
			"lastname": lastName
		}
		dataAnswerStr = system.util.jsonEncode(dataAnswer)

		_insertSignature(dbConnection, dataAnswerStr, papoId, userName,
		                 workstationNodeId, nodeId, workstationId, registerCode)

		alerts.actionSuccess('Formulario firmado', message='El formulario fue firmado correctamente')
		root.view.custom.refreshTable = root.view.custom.refreshTable + 1

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in supervisor sign from selection: " + str(e))


def authenticateAndSign(popup):
	"""
	Authenticate a supervisor via popup and execute signature.

	Validates credentials and role, then validates workstation IP
	for Supervisor_PAPO (Administrator/INTEGRADOR skip IP), then signs.

	Args:
		popup (Component): The popup AceptButton component

	Returns:
		None
	"""
	try:
		ref = getattr(popup.view.params, "reference", "papo_core.sign")
		logger = system.util.getLogger(ref)
		userName = popup.view.custom.user
		password = popup.view.custom.password

		if not userName or not password:
			alerts.showAlert(state='warning', title='Campos Requeridos',
			                 message='Ingrese usuario y contrasena',
			                 btnTextPrimary='Aceptar', btnActionPrimary='')
			return

		# Authenticate
		if not system.security.validateUser(userName, password):
			alerts.showAlert(state='error', title='Error de Autenticacion',
			                 message='Usuario o contrasena incorrectos',
			                 btnTextPrimary='Aceptar', btnActionPrimary='')
			return

		# Get user roles
		userSource = popup.session.custom.userSource
		try:
			userInfo = system.user.getUser(userSource, userName)
			userRoles = list(userInfo.getRoles())
		except Exception as e:
			logger.error("Failed to get roles: " + str(e))
			userRoles = []

		# Validate allowed roles
		userRolesUpper = set([r.upper() for r in userRoles])
		allowedRolesUpper = set([r.upper() for r in ALLOWED_ROLES])

		if not (userRolesUpper & allowedRolesUpper):
			alerts.showAlert(state='error', title='Acceso Denegado',
			                 message='El usuario ' + str(userName) + ' no cuenta con los permisos para firmar',
			                 btnTextPrimary='Aceptar', btnActionPrimary='')
			return

		# Validate IP for Supervisor_PAPO only
		isIpExempt = bool(set(userRoles) & IP_EXEMPT_ROLES)

		if not isIpExempt:
			dbConnection = popup.view.params.dbConnection
			workstationId = popup.view.params.workstationId

			ipQuery = "SELECT IpAddress FROM workstation WHERE ID = ?"
			ipResult = system.db.runPrepQuery(ipQuery, [workstationId], dbConnection)
			allowedIp = str(ipResult.getValueAt(0, 0)).strip() if ipResult.getRowCount() > 0 else ""

			if not _validateWorkstationIp(popup.session, allowedIp):
				alerts.showAlert(state='error', title='Estacion no valida',
				                 message='No se encuentra en la estacion de trabajo correspondiente para firmar este formulario',
				                 btnTextPrimary='Aceptar', btnActionPrimary='')
				return

		# Get user details
		try:
			firstName = userInfo.get("firstname") or ""
			lastName = userInfo.get("lastname") or ""
		except Exception:
			firstName = ""
			lastName = ""

		# Build and insert signature
		dataAnswer = {
			"user": userName,
			"role": userRoles,
			"name": firstName,
			"lastname": lastName
		}
		dataAnswerStr = system.util.jsonEncode(dataAnswer)

		papoId = popup.view.params.papoId
		nodeId = popup.view.params.nodeId
		registerCode = popup.view.params.registerCode
		workstationNodeId = popup.view.params.workstationNodeId
		workstationId = popup.view.params.workstationId
		dbConnection = popup.view.params.dbConnection
		reference = popup.view.params.reference

		_insertSignature(dbConnection, dataAnswerStr, papoId, userName,
		                 workstationNodeId, nodeId, workstationId, registerCode)

		fullName = (str(firstName) + ' ' + str(lastName)).strip() or userName
		alerts.actionSuccess(
			title='Firma Exitosa',
			message='El formulario ' + str(reference) + ' ha sido firmado correctamente por ' + fullName
		)
		system.perspective.closePopup("supervisorAuthPopup")

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in supervisor authentication: " + str(e))
		alerts.showAlert(state='error', title='Error del Sistema',
		                 message='Ocurrio un error inesperado. Contacte al administrador.',
		                 btnTextPrimary='Aceptar', btnActionPrimary='')


def autoCloseOpenForms(dbConnection):
	"""
	Auto-close PAPO forms left open past the shift boundary.

	Runs from a Gateway Scheduled Script at fixed times, 10 minutes after each shift change (06:10, 14:10,
	22:10): the operators get those 10 minutes to sign their forms; whatever is still open was left behind.
	Finds the latest registerhistory row per PapoID/WorkstationNodeID; when it is "En proceso" (a saved
	form) or "Revisado" (the supervisor signed, the operator did not) and the cycle started before the
	current shift, inserts the same closing pair signOperator() would (type 10 Finalizado + type 12 Sin
	Iniciar, RegisterCode + 1), attributing the closure to the operator who saved the last form of the cycle
	and tagging the comment with the shift of the closed cycle, the closing time and "Cierre automatico".
	A cycle started in the current shift (a form opened during the grace minutes) is left open.
	Forms whose node is Granja de acidos or Metalurgia (and their lines and cells) are skipped since
	they intentionally span multiple shifts.

	Args:
		dbConnection (str): Database connection name.

	Returns:
		int: Number of forms auto-closed.
	"""
	try:
		logger = system.util.getLogger("papo_core.sign.autoCloseOpenForms")
		now = system.date.now()
		shiftStart = _shiftStart(now)

		from java.util import Calendar, TimeZone
		cal = Calendar.getInstance(TimeZone.getTimeZone("America/Bogota"))
		cal.setTime(now)
		timeStr = "{:02d}:{:02d}".format(cal.get(Calendar.HOUR_OF_DAY), cal.get(Calendar.MINUTE))

		# Nodes excluded from auto-close: the roots, their children and grandchildren (AREA > LINE > CELL)
		roots = list(AUTO_CLOSE_EXCLUDED_ROOTS)
		marks = ", ".join("?" for _ in roots)
		excludedQuery = """
			SELECT n.ID
			FROM node n
			LEFT JOIN node p ON p.ID = n.ParentNodeID
			WHERE n.ID IN ({0}) OR n.ParentNodeID IN ({0}) OR p.ParentNodeID IN ({0})
		""".format(marks)
		excludedResult = system.db.runPrepQuery(excludedQuery, roots * 3, dbConnection)
		excludedNodeIds = set(
			int(excludedResult.getValueAt(i, 0)) for i in range(excludedResult.getRowCount())
		)

		# Latest register per PapoID/WorkstationNodeID that leaves the cycle open, with the time the cycle started
		# Tiebreak by Timestamp then ID: historical RegisterCode duplicates exist
		# for some stations (pre-dating the signOperator RegisterCode fix), so
		# RegisterCode alone is not always unique per PapoID/WorkstationNodeID
		openQuery = """
			SELECT latest.PapoID, latest.WorkstationNodeID, latest.NodeID, latest.WorkstationID,
				latest.RegisterCode, latest.[User],
				(
					SELECT MIN(r.[Timestamp]) FROM registerhistory r
					WHERE r.PapoID = latest.PapoID AND r.WorkstationNodeID = latest.WorkstationNodeID
						AND r.RegisterCode = latest.RegisterCode AND r.RegisterTypeID NOT IN (10, 12)
				) AS CycleStart,
				(
					SELECT u.[User] FROM registerhistory u WHERE u.ID = (
						SELECT MAX(r.ID) FROM registerhistory r
						WHERE r.PapoID = latest.PapoID AND r.WorkstationNodeID = latest.WorkstationNodeID
							AND r.RegisterCode = latest.RegisterCode AND r.RegisterTypeID NOT IN (10, 12)
					)
				) AS CycleUser
			FROM (
				SELECT
					PapoID, WorkstationNodeID, NodeID, WorkstationID, RegisterCode, [User], Status,
					ROW_NUMBER() OVER (
						PARTITION BY PapoID, WorkstationNodeID
						ORDER BY RegisterCode DESC, [Timestamp] DESC, ID DESC
					) AS rn
				FROM registerhistory
			) latest
			WHERE latest.rn = 1 AND latest.Status IN (?, ?)
		"""
		openResult = system.db.runPrepQuery(openQuery, ["En proceso", "Revisado"], dbConnection)

		insertSql = """
			INSERT INTO registerhistory (
				[Timestamp], DataAnswer, Status, PapoID, RegisterTypeID,
				[User], WorkstationNodeID, NodeID, WorkstationID, RegisterCode
			)
			VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
		"""

		closedCount = 0
		for i in range(openResult.getRowCount()):
			papoID = openResult.getValueAt(i, "PapoID")
			workstationNodeID = openResult.getValueAt(i, "WorkstationNodeID")
			nodeID = openResult.getValueAt(i, "NodeID")
			workstationID = openResult.getValueAt(i, "WorkstationID")
			regCode = int(openResult.getValueAt(i, "RegisterCode"))
			# The operator who saved the last form of the cycle (the last row may be the supervisor's signature)
			lastUser = openResult.getValueAt(i, "CycleUser") or openResult.getValueAt(i, "User")
			cycleStart = openResult.getValueAt(i, "CycleStart")

			if workstationNodeID is None or nodeID is None or int(nodeID) in excludedNodeIds:
				continue
			# Only cycles started before this shift: a form opened in the grace minutes belongs to the new shift
			if cycleStart is None or not system.date.isBefore(cycleStart, shiftStart):
				continue

			comment = "T: {}, H: {} - Cierre automatico".format(papo_core.ui.getShift(cycleStart), timeStr)
			regPayload = {
				"user": lastUser,
				"role": "SYSTEM",
				"name": "Cierre",
				"lastname": "Automatico",
				"comment": comment
			}

			system.db.runPrepUpdate(insertSql, [
				now, system.util.jsonEncode(regPayload), "Finalizado", papoID, 10,
				lastUser, workstationNodeID, nodeID, workstationID, regCode
			], dbConnection)

			system.db.runPrepUpdate(insertSql, [
				now, "{}", "Sin Iniciar", papoID, 12,
				lastUser, workstationNodeID, nodeID, workstationID, regCode + 1
			], dbConnection)

			closedCount += 1

		# logger.info("Auto-closed {} open PAPO forms at shift boundary".format(closedCount))
		return closedCount

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in auto-close job: " + str(e))
		return 0


def _localTime(date):
	"""Return HH:MM of a date in plant local time (America/Bogota)."""
	from java.util import Calendar, TimeZone
	cal = Calendar.getInstance(TimeZone.getTimeZone("America/Bogota"))
	cal.setTime(date)
	return "{:02d}:{:02d}".format(cal.get(Calendar.HOUR_OF_DAY), cal.get(Calendar.MINUTE))


def _normalizeName(name):
	"""Lowercase full name with single spaces, to compare the dropdown text with the user source."""
	return u" ".join(unicode(name or u"").split()).lower()


def _supervisorIds(userSources):
	"""Full name -> username of every Supervisor_PAPO user, with the full name built as supervisorOpt builds
	the dropdown text. The first user source that has the name wins; a source that cannot be read is skipped."""
	logger = system.util.getLogger("papo_core.sign")
	ids = {}
	for userSource in userSources:
		try:
			users = system.user.getUsers(userSource)
		except Exception as e:
			logger.warn("Auto-review could not read user source '{}': {}".format(userSource, str(e)))
			continue
		for user in users or []:
			if "Supervisor_PAPO" not in list(user.getRoles()):
				continue
			username = user.get("Username")
			fullName = " ".join([n for n in (user.get("FirstName"), user.get("LastName")) if n]) or username
			key = _normalizeName(fullName)
			if key and key not in ids:
				ids[key] = username
	return ids


def _cycleSupervisor(papoID, workstationNodeID, regCode, fromId, dbConnection):
	"""Supervisor chosen in the cycle's Inicio (papoitem "Supervisor" of the start form, as Gestion Gerencia
	reads it): the answer of the newest Inicio that has one, or None."""
	sql = """
		SELECT rh.DataAnswer, pi.ID AS ItemID
		FROM registerhistory rh
		JOIN papo p ON p.ID = rh.PapoID
		JOIN papoitem pi
			ON pi.PapoID = COALESCE(p.MasterPapoID, p.ID)
			AND pi.RegisterTypeID = 7
			AND LOWER(RTRIM(LTRIM(REPLACE(pi.Description, '.', '')))) = 'supervisor'
		WHERE rh.ID > ? AND rh.PapoID = ? AND rh.WorkstationNodeID = ? AND rh.RegisterCode = ?
			AND rh.RegisterTypeID = 7
		ORDER BY rh.ID DESC
	"""
	ds = system.db.runPrepQuery(sql, [fromId, papoID, workstationNodeID, regCode], dbConnection)
	for i in range(ds.getRowCount()):
		raw = ds.getValueAt(i, "DataAnswer")
		itemID = ds.getValueAt(i, "ItemID")
		try:
			parsed = system.util.jsonDecode(raw) if raw else None
		except:
			continue
		items = parsed.get("items", []) if isinstance(parsed, dict) else (parsed or [])
		for item in items:
			if not isinstance(item, dict) or item.get("papoItemID") is None:
				continue
			try:
				sameItem = int(item.get("papoItemID")) == int(itemID)
			except:
				continue
			answer = item.get("answer")
			if sameItem and isinstance(answer, basestring) and answer.strip():
				return answer.strip()
	return None


def autoReviewOpenForms(dbConnection, minutes=AUTO_REVIEW_MINUTES, userSources=AUTO_REVIEW_USER_SOURCES):
	"""
	Mark as reviewed the forms that no supervisor signed in time.

	Runs from a Gateway Timer Script every 5 minutes. It replaces the automatic "NA" signature of
	Page/Gestion, which ran only while a Gestion session was open (late, when someone opened it) and once
	per open session (duplicates). A cycle is due when the last row of its form at the station is
	"En proceso", the last Inicio (type 7) of the cycle is more than `minutes` old and no supervisor
	"Revisado" came after that Inicio; a supervisor signature before the term stops it. A new Inicio in the
	same cycle (Granja de acidos spans shifts) starts a new term. Inserts one type 10 "Revisado" with the
	gateway time and role SYSTEM, only if the cycle has no review after that Inicio yet. Like the automatic
	closure (which carries the operator), it carries the supervisor in charge: the Global ID of the supervisor
	chosen in the cycle's Inicio, looked up by full name in the user sources (the name itself when no user
	matches, AUTO_REVIEW_NO_SUPERVISOR when the Inicio names none). It is not a signature of that supervisor:
	the reports, Gestion Gerencia and the supervisor signature leave role SYSTEM out. Reads only the rows of the
	last AUTO_REVIEW_WINDOW_HOURS hours (an ID range found from the newest row), so the cost does not grow
	with the table; the user sources are read only when a due cycle names a supervisor.

	Version: 1.0.0

	Changelog:
		2026-12-02 | William M. | v1.0.0 - Initial version

	Args:
		dbConnection (str): Database connection name.
		minutes (int): Minutes after the Inicio before the automatic review. Default AUTO_REVIEW_MINUTES (180).
		userSources (tuple): User sources searched for the supervisor's Global ID, in order. Default
			AUTO_REVIEW_USER_SOURCES.

	Returns:
		int: Number of forms reviewed automatically.
	"""
	try:
		now = system.date.now()
		since = system.date.addHours(now, -AUTO_REVIEW_WINDOW_HOURS)
		deadline = system.date.addMinutes(now, -int(minutes))

		# Last row older than the window: walks the clustered index (ID) back from the newest row
		boundary = system.db.runPrepQuery(
			"SELECT TOP 1 ID FROM registerhistory WHERE [Timestamp] < ? ORDER BY ID DESC", [since], dbConnection
		)
		fromId = boundary.getValueAt(0, 0) if boundary.getRowCount() > 0 else 0

		# One pass over the window: last row of each form at each station, last Inicio and last review of its cycle
		dueQuery = """
			SELECT PapoID, WorkstationNodeID, NodeID, WorkstationID, RegisterCode, StartTime
			FROM (
				SELECT PapoID, WorkstationNodeID, NodeID, WorkstationID, RegisterCode, Status,
					ROW_NUMBER() OVER (
						PARTITION BY PapoID, WorkstationNodeID
						ORDER BY RegisterCode DESC, [Timestamp] DESC, ID DESC
					) AS rn,
					MAX(CASE WHEN RegisterTypeID = 7 THEN [Timestamp] END)
						OVER (PARTITION BY PapoID, WorkstationNodeID, RegisterCode) AS StartTime,
					MAX(CASE WHEN RegisterTypeID = 10 AND Status = ? THEN [Timestamp] END)
						OVER (PARTITION BY PapoID, WorkstationNodeID, RegisterCode) AS LastReview
				FROM registerhistory
				WHERE ID > ?
			) w
			WHERE rn = 1 AND Status = ? AND StartTime < ?
				AND (LastReview IS NULL OR LastReview < StartTime)
		"""
		dueResult = system.db.runPrepQuery(dueQuery, ["Revisado", fromId, "En proceso", deadline], dbConnection)

		# Inserts the review only if the cycle still has none after its Inicio
		insertSql = """
			INSERT INTO registerhistory (
				[Timestamp], DataAnswer, Status, PapoID, RegisterTypeID,
				[User], WorkstationNodeID, NodeID, WorkstationID, RegisterCode
			)
			SELECT ?, ?, ?, ?, 10, ?, ?, ?, ?, ?
			WHERE NOT EXISTS (
				SELECT 1 FROM registerhistory
				WHERE ID > ? AND PapoID = ? AND WorkstationNodeID = ? AND RegisterCode = ?
					AND RegisterTypeID = 10 AND Status = ? AND [Timestamp] >= ?
			)
		"""

		term = "{} h".format(int(minutes) // 60) if int(minutes) % 60 == 0 else "{} min".format(int(minutes))
		supervisorIds = None
		reviewedCount = 0
		for i in range(dueResult.getRowCount()):
			papoID = dueResult.getValueAt(i, "PapoID")
			workstationNodeID = dueResult.getValueAt(i, "WorkstationNodeID")
			nodeID = dueResult.getValueAt(i, "NodeID")
			workstationID = dueResult.getValueAt(i, "WorkstationID")
			regCode = dueResult.getValueAt(i, "RegisterCode")
			startTime = dueResult.getValueAt(i, "StartTime")

			# Supervisor in charge: Global ID of the supervisor chosen in the Inicio ([User] is varchar(100))
			supervisorName = _cycleSupervisor(papoID, workstationNodeID, regCode, fromId, dbConnection)
			if supervisorName:
				if supervisorIds is None:
					supervisorIds = _supervisorIds(userSources)
				reviewUser = (supervisorIds.get(_normalizeName(supervisorName)) or supervisorName)[:100]
			else:
				reviewUser = AUTO_REVIEW_NO_SUPERVISOR

			comment = "T: {}, Inicio: {} - Revision automatica: sin firma del supervisor {} despues del Inicio".format(
				papo_core.ui.getShift(startTime), _localTime(startTime), term
			)
			payload = {
				"user": reviewUser,
				"role": "SYSTEM",
				"name": "Revision",
				"lastname": "Automatica",
				"supervisor": supervisorName or "",
				"comment": comment
			}

			reviewedCount += system.db.runPrepUpdate(insertSql, [
				now, system.util.jsonEncode(payload), "Revisado", papoID,
				reviewUser, workstationNodeID, nodeID, workstationID, regCode,
				fromId, papoID, workstationNodeID, regCode, "Revisado", startTime
			], dbConnection)

		return reviewedCount

	except Exception as e:
		system.util.getLogger("papo_core.sign").error("Error in auto-review job: " + str(e))
		return 0
