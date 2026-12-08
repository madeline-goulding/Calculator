"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    status = "OK"
    result = 0
    errorCode = ""

    try:
        a_num = float(a_text)
        b_num = float(b_text)
    except:
        status = "ERROR"
        errorCode = "INVALID_NUMBER"

    if status == "OK":
        if operation == "add": result = add(a_num,b_num)
        elif operation == "subtract": result = subtract(a_num,b_num)
        elif operation == "multiply": result = multiply(a_num,b_num)
        elif operation == "divide":
            if b_num == 0:
                status = "ERROR"
                errorCode = "DIVISION_BY_ZERO"
            else:
                result = divide(a_num,b_num)
        else:
            status = "ERROR"
            errorCode = "UNKNOWN_OPERATION"

    return (status,result,errorCode)




    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    raise NotImplementedError("Complete process_calculation for the coursework")
