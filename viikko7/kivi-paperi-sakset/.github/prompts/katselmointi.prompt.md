---
description: 'Review the project code and report findings as a list.'
agent: 'ask'
---
Review the project code and report findings as a list:
- Coverage and quality of the tests
- Favour composition over inheritance
- Use of static factory method/s.
- Use of design patern/s.
- Encapsulation and information hiding
- Extraction of common code into a superclass or utility class
- Use of template method/s.
- Use of stack factor/ies and builder/s.
- Security of the application, e.g. whether it is vulnerable to SQL injection, XSS, CSRF, etc; whether it is started with setting ``debug=True` in production; whether it uses HTTPS, etc.

The review must cover the whole project and must not be limited to git diff, i.e. the latest changes.
There must be a list of all source code and test files of the project and goes through each one.
The agent does the review itself and does not delegate it to a subagent.
Do not change files during the review.
Each aspect is handled in its own section, and if nothing worth remarking is found for some aspect, this is stated with a justification.
For each finding, the file and lines and a suggested fix are given.
At the end of the report, all files that were gone through are listed.