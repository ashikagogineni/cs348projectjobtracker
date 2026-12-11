from flask import Flask, render_template, request, redirect, url_for
import os
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")


def get_db_connection():
    connection = psycopg2.connect(
        DATABASE_URL,
        sslmode="require",
        cursor_factory=RealDictCursor
    )

    connection.set_session(
        isolation_level="SERIALIZABLE",
        autocommit=False
    )

    return connection


@app.route("/")
def home():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT applications.id,
               applications.company_id,
               applications.status_id,
               applications.position,
               applications.application_date,
               companies.name AS company_name,
               statuses.name AS status_name
        FROM applications
        JOIN companies
            ON applications.company_id = companies.id
        JOIN statuses
            ON applications.status_id = statuses.id
        ORDER BY applications.application_date DESC
    """)

    applications = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "index.html",
        applications=applications
    )


@app.route("/add", methods=["GET", "POST"])
def add_application():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, name FROM companies ORDER BY name"
    )
    companies = cursor.fetchall()

    cursor.execute(
        "SELECT id, name FROM statuses ORDER BY id"
    )
    statuses = cursor.fetchall()

    if request.method == "POST":
        company_id = request.form["company_id"]
        status_id = request.form["status_id"]
        position = request.form["position"]
        application_date = request.form["application_date"]

        try:
            cursor.execute("""
                INSERT INTO applications
                    (company_id, status_id, position, application_date)
                VALUES (%s, %s, %s, %s)
            """, (
                company_id,
                status_id,
                position,
                application_date
            ))

            connection.commit()

        except psycopg2.Error:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

        return redirect(url_for("home"))

    cursor.close()
    connection.close()

    return render_template(
        "form.html",
        page_title="Add Application",
        companies=companies,
        statuses=statuses,
        application=None
    )


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_application(id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM applications WHERE id = %s",
        (id,)
    )

    application = cursor.fetchone()

    cursor.execute(
        "SELECT id, name FROM companies ORDER BY name"
    )
    companies = cursor.fetchall()

    cursor.execute(
        "SELECT id, name FROM statuses ORDER BY id"
    )
    statuses = cursor.fetchall()

    if request.method == "POST":
        company_id = request.form["company_id"]
        status_id = request.form["status_id"]
        position = request.form["position"]
        application_date = request.form["application_date"]

        try:
            cursor.execute("""
                UPDATE applications
                SET company_id = %s,
                    status_id = %s,
                    position = %s,
                    application_date = %s
                WHERE id = %s
            """, (
                company_id,
                status_id,
                position,
                application_date,
                id
            ))

            connection.commit()

        except psycopg2.Error:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

        return redirect(url_for("home"))

    cursor.close()
    connection.close()

    return render_template(
        "form.html",
        page_title="Edit Application",
        companies=companies,
        statuses=statuses,
        application=application
    )


@app.route("/delete/<int:id>", methods=["POST"])
def delete_application(id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM applications WHERE id = %s",
            (id,)
        )

        connection.commit()

    except psycopg2.Error:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("home"))


@app.route("/report")
def report():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, name FROM companies ORDER BY name"
    )
    companies = cursor.fetchall()

    cursor.execute(
        "SELECT id, name FROM statuses ORDER BY id"
    )
    statuses = cursor.fetchall()

    company_id = request.args.get("company_id", "")
    status_id = request.args.get("status_id", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    query = """
        SELECT applications.id,
               applications.position,
               applications.application_date,
               companies.name AS company_name,
               statuses.name AS status_name
        FROM applications
        JOIN companies
            ON applications.company_id = companies.id
        JOIN statuses
            ON applications.status_id = statuses.id
        WHERE 1 = 1
    """

    parameters = []

    if company_id:
        query += " AND applications.company_id = %s"
        parameters.append(company_id)

    if status_id:
        query += " AND applications.status_id = %s"
        parameters.append(status_id)

    if start_date:
        query += " AND applications.application_date >= %s"
        parameters.append(start_date)

    if end_date:
        query += " AND applications.application_date <= %s"
        parameters.append(end_date)

    query += " ORDER BY applications.application_date DESC"

    cursor.execute(
        query,
        parameters
    )

    applications = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "report.html",
        applications=applications,
        companies=companies,
        statuses=statuses,
        selected_company=company_id,
        selected_status=status_id,
        start_date=start_date,
        end_date=end_date
    )


if __name__ == "__main__":
    app.run(debug=True)