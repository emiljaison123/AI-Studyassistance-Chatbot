from config import load_model

model = load_model()

def get_response(user_input):

    try:

        response = model.generate_content(user_input)

        return response.text

    except Exception as e:

        return f"Error: {e}"