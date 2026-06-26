
def secure_function(user_input):
    # Validate input to prevent injection attacks
    if not isinstance(user_input, str) or len(user_input) > 100:
        raise ValueError("Invalid input")

    # Use parameterized queries to prevent SQL injection
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (user_input,))

    # Sanitize output to prevent XSS
    safe_output = escape_html(cursor.fetchall())
    return safe_output

def escape_html(data):
    # Simple HTML escape function
    return data.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# Recommendations for secure coding
def recommendations():
    print("1. Always validate and sanitize user inputs.")
    print("2. Use parameterized queries for database access.")
    print("3. Implement proper error handling.")
    print("4. Regularly update dependencies and libraries.")
    print("5. Conduct regular security audits and code reviews.")

# Document findings
def document_findings():
    findings = {
        "vulnerabilities": ["SQL Injection", "XSS"],
        "remediation_steps": [
            "Implement input validation.",
            "Use secure coding practices.",
            "Conduct regular security training."
        ]
    }
    return findings