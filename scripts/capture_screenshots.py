from pathlib import Path
from time import sleep

from playwright.sync_api import Page, sync_playwright


BASE_URL = "http://127.0.0.1:5000"
VIEWPORT = {"width": 1920, "height": 1080}
SCREENSHOT_DIR = Path(__file__).resolve().parents[1] / "docs" / "screenshots"


USERS = {
    "admin": {"email": "admin@example.com", "password": "admin123"},
    "manager": {"email": "manager@example.com", "password": "manager123"},
    "agent": {"email": "agent@example.com", "password": "agent123"},
    "employee": {"email": "employee@example.com", "password": "employee123"},
}


PUBLIC_SCREENSHOTS = [
    ("Login Page", "/login", "01-login-page.png"),
]

ROLE_SCREENSHOTS = {
    "admin": [
        ("Admin Dashboard", "/dashboard/", "02-admin-dashboard.png"),
        ("Ticket Queue", "/tickets/", "03-admin-ticket-queue.png"),
        ("Ticket Details", "/tickets/1", "04-admin-ticket-details.png"),
        ("Applications Registry", "/applications/", "05-admin-applications.png"),
        ("Assets Inventory", "/assets/", "06-admin-assets.png"),
        ("Reports - Ticket Summary", "/reports/?type=ticket-summary", "07-admin-reports-ticket-summary.png"),
        ("Reports - SLA Performance", "/reports/?type=sla-performance", "08-admin-reports-sla-performance.png"),
        ("Audit Logs", "/audit-logs/", "09-admin-audit-logs.png"),
    ],
    "manager": [
        ("Manager Dashboard", "/dashboard/", "10-manager-dashboard.png"),
        ("Manager Reports", "/reports/", "11-manager-reports.png"),
    ],
    "agent": [
        ("Agent Dashboard", "/dashboard/", "12-agent-dashboard.png"),
        ("Assigned Ticket Queue", "/tickets/", "13-agent-ticket-queue.png"),
        ("Overdue Tickets", "/tickets/overdue", "14-agent-overdue-tickets.png"),
    ],
    "employee": [
        ("Employee Dashboard", "/dashboard/", "15-employee-dashboard.png"),
        ("My Tickets", "/tickets/", "16-employee-my-tickets.png"),
        ("Create Ticket", "/tickets/create", "17-employee-create-ticket.png"),
    ],
}


def stable_wait(page: Page) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=5000)
    except Exception:
        page.wait_for_load_state("domcontentloaded", timeout=5000)
    sleep(0.6)


def close_alerts(page: Page) -> None:
    close_buttons = page.locator(".alert .btn-close")
    for index in range(close_buttons.count()):
        close_buttons.nth(index).click()
    sleep(0.2)


def capture(page: Page, title: str, path: str, filename: str) -> None:
    page.goto(f"{BASE_URL}{path}")
    stable_wait(page)
    close_alerts(page)
    output_path = SCREENSHOT_DIR / filename
    page.screenshot(path=str(output_path), full_page=False)
    print(f"Saved {title}: {output_path}")


def login(page: Page, email: str, password: str) -> None:
    page.goto(f"{BASE_URL}/login")
    stable_wait(page)
    page.fill('input[name="email"]', email)
    page.fill('input[name="password"]', password)
    page.click('form button[type="submit"]')
    stable_wait(page)
    close_alerts(page)


def logout(page: Page) -> None:
    page.goto(f"{BASE_URL}/logout")
    stable_wait(page)


def main() -> None:
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(
            viewport=VIEWPORT,
            device_scale_factor=1,
        )
        page = context.new_page()

        for title, path, filename in PUBLIC_SCREENSHOTS:
            capture(page, title, path, filename)

        for role, screenshots in ROLE_SCREENSHOTS.items():
            user = USERS[role]
            login(page, user["email"], user["password"])
            for title, path, filename in screenshots:
                capture(page, title, path, filename)
            logout(page)

        browser.close()

    print(f"Screenshot capture complete. Files saved in {SCREENSHOT_DIR}")


if __name__ == "__main__":
    main()
