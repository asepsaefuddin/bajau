def find_login_button(elements):

    for el in elements:

        if el.get("id") == "login-button":
            return el

        if el.get("value") == "Login":
            return el

    return None