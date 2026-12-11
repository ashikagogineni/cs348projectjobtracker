DROP TABLE IF EXISTS applications;
DROP TABLE IF EXISTS statuses;
DROP TABLE IF EXISTS companies;

CREATE TABLE companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE statuses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER NOT NULL,
    status_id INTEGER NOT NULL,
    position TEXT NOT NULL,
    application_date TEXT NOT NULL,

    FOREIGN KEY (company_id) REFERENCES companies(id),
    FOREIGN KEY (status_id) REFERENCES statuses(id)
);

CREATE INDEX IF NOT EXISTS idx_applications_company_status_date
ON applications(company_id, status_id, application_date);

CREATE INDEX IF NOT EXISTS idx_applications_status_date
ON applications(status_id, application_date);

CREATE INDEX IF NOT EXISTS idx_applications_date
ON applications(application_date);

INSERT INTO companies (name) VALUES
('Amazon'),
('Google'),
('Microsoft'),
('JPMorgan Chase'),
('Adobe');

INSERT INTO statuses (name) VALUES
('Applied'),
('Interview'),
('Offer'),
('Rejected');

INSERT INTO applications
(company_id, status_id, position, application_date)
VALUES
(2, 1, 'Software Engineering Intern', '2026-10-20'),
(3, 2, 'Data Science Intern', '2026-10-25'),
(1, 1, 'Business Analyst Intern', '2026-11-01'),
(4, 3, 'Technology Analyst Intern', '2026-10-15'),
(5, 4, 'Software Engineering Intern', '2026-09-30');