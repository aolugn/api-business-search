# create simple HTML report
def create_html(name, capital, category, html_items):
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>API Mashup Report</title>

        <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f9f9f9;
            color: #333;
        }}

        h1 {{
            font-size: 32px;
        }}

        h2 {{
            margin-top: 30px;
        }}

        p {{
            font-size: 16px;
        }}

        ul {{
            margin-top: 10px;
        }}

        li {{
            margin-bottom: 6px;
        }}
        </style>
    </head>
    <body>
        <h1>API Mashup Report</h1>
        <p><strong>Country:</strong> {name}</p>
        <p><strong>Capital:</strong> {capital}</p>
        <p><strong>Category:</strong> {category}</p>
        <h2>Results</h2>
        <ul>
            {''.join(html_items)}
        </ul>
    </body>
    </html>
    """

    with open("report.html", "w", encoding="utf-8") as file:
        file.write(html_content)

    print("\nreport.html created")