import flask

# Prevent app.run() from starting a live server during pytest imports
flask.Flask.run = lambda self, *args, **kwargs: None
