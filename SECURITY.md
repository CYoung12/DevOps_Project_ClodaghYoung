# Security Policy

## Supported Versions

The latest development version of Secure Password Manager is currently supported. This project is under active development as part of a DevOps continuous assessment.

## Reporting a Vulnerability

Security vulnerabilities should be reported privately to the repository owner.

Please include:

- A description of the vulnerability.
- Steps to reproduce the issue.
- The potential security impact.
- Suggested improvements, where possible.

Do not include real passwords or sensitive information in public GitHub issues.

## Security Best Practices

The project aims to implement the following security measures:

- Secure password input using getpass.
- Secure password generation using Python's secrets module.
- Password hashing and salting using bcrypt.
- Secure storage of password hashes.
- Parameterised database queries.
- Automated security scanning using GitHub Actions.
- Dependency vulnerability scanning.

Plaintext passwords must not be stored in the repository or database.

## Responsible Disclosure

Reported vulnerabilities will be reviewed and investigated. Where possible, security issues will be resolved before details are publicly disclosed.

## Automated Security Testing

Bandit, CodeQL and pip-audit are planned to identify potential vulnerabilities throughout development.