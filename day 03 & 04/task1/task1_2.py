default_settings = {
    "theme": "light",
    "language": "hindi",
    "notifications": True
}

user_settings = {
    "theme": "dark",
    "language": "English"
}

settings = {**default_settings, **user_settings}

print(settings)
