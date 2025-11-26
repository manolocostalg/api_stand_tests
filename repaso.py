import sender_stand_request
import data

# ---------------------------------------------------------
# FUNCIÓN GENERADORA DE CUERPO (primer nombre dinámico)
# ---------------------------------------------------------
def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body


# ---------------------------------------------------------
# FUNCIÓN POSITIVA (Pruebas que deben pasar)
# ---------------------------------------------------------
def positive_assert(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""

    users_table_response = sender_stand_request.get_users_table()

    str_user = (
        user_body["firstName"] + "," + user_body["phone"] + "," +
        user_body["address"] + ",,," + user_response.json()["authToken"]
    )

    assert users_table_response.text.count(str_user) == 1


# ---------------------------------------------------------
# FUNCIÓN NEGATIVA 1: Fallos por símbolos / longitud
# ---------------------------------------------------------
def negative_assert_symbol(first_name):
    user_body = get_user_body(first_name)

    response = sender_stand_request.post_new_user(user_body)

    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == \
        "Has introducido un nombre de usuario no válido. " \
        "El nombre solo puede contener letras del alfabeto latino, " \
        "la longitud debe ser de 2 a 15 caracteres."


# ---------------------------------------------------------
# FUNCIÓN NEGATIVA 2: Fallos por no incluir firstName
# ---------------------------------------------------------
def negative_assert_no_firstname(user_body):
    response = sender_stand_request.post_new_user(user_body)

    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "No se han aprobado todos los parámetros requeridos"


# ---------------------------------------------------------
# PRUEBA 1: 2 letras (positiva)
# ---------------------------------------------------------
def test_create_user_2_letter_in_first_name_get_success_response():
    positive_assert("Aa")


# ---------------------------------------------------------
# PRUEBA 2: 15 letras (positiva)
# ---------------------------------------------------------
def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Aaaaaaaaaaaaaaa")


# ---------------------------------------------------------
# PRUEBA 3: 1 letra (negativa)
# ---------------------------------------------------------
def test_create_user_1_letter_in_first_name_get_error_response():
    negative_assert_symbol("A")


# ---------------------------------------------------------
# PRUEBA 4: 16 letras (negativa)
# ---------------------------------------------------------
def test_create_user_16_letter_in_first_name_get_error_response():
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")


# ---------------------------------------------------------
# PRUEBA 5: Contiene espacio (negativa)
# ---------------------------------------------------------
def test_create_user_has_space_in_first_name_get_error_response():
    negative_assert_symbol("A Aaa")


# ---------------------------------------------------------
# PRUEBA 6: Contiene símbolos especiales (negativa)
# ---------------------------------------------------------
def test_create_user_has_special_symbol_in_first_name_get_error_response():
    negative_assert_symbol("\"№%@\",")


# ---------------------------------------------------------
# PRUEBA 7: Contiene números (negativa)
# ---------------------------------------------------------
def test_create_user_has_number_in_first_name_get_error_response():
    negative_assert_symbol("123")


# ---------------------------------------------------------
# PRUEBA 8: No contiene firstName (negativa)
# ---------------------------------------------------------
def test_create_user_no_first_name_get_error_response():
    user_body = data.user_body.copy()
    user_body.pop("firstName")
    negative_assert_no_firstname(user_body)


# ---------------------------------------------------------
# PRUEBA 9: firstName vacío (negativa)
# ---------------------------------------------------------
def test_create_user_empty_first_name_get_error_response():
    user_body = get_user_body("")
    negative_assert_no_firstname(user_body)


# ---------------------------------------------------------
# PRUEBA 10: firstName es un número (negativa)
# ---------------------------------------------------------
def test_create_user_number_type_first_name_get_error_response():
    user_body = get_user_body(12)
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400