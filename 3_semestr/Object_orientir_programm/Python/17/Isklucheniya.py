class PasswordException(Exception):
	pass

class LengthException(PasswordException):
	pass

class RegisterException(PasswordException):
	pass

class DigitException(PasswordException):
	pass

def check_password(password: str):
	if (len(password)<6):
		raise LengthException
	elif (password.upper() == password) or (password.lower() == password):
		raise RegisterException
	elif not (('0' in password) or ('1' in password) or ('2' in password) or \
		('3' in password) or ('4' in password) or ('5' in password) or \
		('6' in password) or ('7' in password) or ('8' in password) or \
		('9' in password)):
		raise DigitException
