def build_status_message(env_name: str, version: str = "1.0.0") -> str:
    return f"App v{version} is live in {env_name}!"


if __name__ == "__main__":
    import os

    env = os.getenv("APP_MODE", "local")
    os.makedirs("dist", exist_ok=True)
    with open("dist/index.html", "w", encoding="utf-8") as f:
        f.write(
            f"<!DOCTYPE html><html><body>"
            f"<h1>{build_status_message(env)}</h1>"
            f"</body></html>"
        )
