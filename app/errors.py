from flask import current_app, jsonify

from app.schemas import ErrorSchema

error_schema = ErrorSchema()


def handle_http_exception(e):
    response = e.get_response()
    response.data = jsonify(error_schema.dump(e)).data

    response.content_type = "application/json"
    return response


def handle_exception(e):
    current_app.logger.exception("Unhandled exception", exc_info=e)
    return jsonify(
        error_schema.dump(
            {
                "code": 500,
                "name": "Internal Server Error",
                "description": "An unexpected error has occurred. Please try again later.",
            }
        )
    ), 500
