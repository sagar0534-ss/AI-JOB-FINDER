import subprocess
import webbrowser
import shutil

def open_application_page(url):
    """Open the employer's official application page. No credentials or submit action are automated."""
    if not url.startswith(("https://", "http://")):
        return "This job link is not a valid web URL."
    chrome = shutil.which("chrome") or shutil.which("google-chrome") or shutil.which("chromium")
    try:
        if chrome:
            subprocess.Popen([chrome, url])
        else:
            webbrowser.open_new_tab(url)
        return "Application page opened. Review the employer's form and enter/confirm your details. This assistant does not press Submit."
    except Exception as exc:
        return f"Could not open browser automatically: {exc}"
