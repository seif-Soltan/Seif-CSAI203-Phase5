
from flask import Flask

from config import Config

from controllers.club_controller import club_bp
from controllers.budget_controller import budget_bp
from controllers.expense_controller import expense_bp
from controllers.event_controller import event_bp
from controllers.report_controller import report_bp


app = Flask(__name__)

app.config.from_object(Config)


# Register all project modules
app.register_blueprint(club_bp)
app.register_blueprint(budget_bp)
app.register_blueprint(expense_bp)
app.register_blueprint(event_bp)
app.register_blueprint(report_bp)


@app.route("/")
def home():
    return """
    <h1>Campus Event & Student Club Hub</h1>

    <ul>
        <li><a href="/clubs">Manage Clubs</a></li>
        <li><a href="/budgets">Budget Allocation</a></li>
        <li><a href="/expenses">Expense Tracking</a></li>
        <li><a href="/events/pending">Approve/Reject Events</a></li>
        <li><a href="/reports">Reports</a></li>
    </ul>
    """


if __name__ == "__main__":
    app.run(debug=True)
