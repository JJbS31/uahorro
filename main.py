
import os
import time
from flask import Flask, send_file, request, render_template_string
from data_processing import generate_dashboard_data

app = Flask(__name__, static_url_path='/static')

@app.route("/")
def index():
    return send_file('src/login.html')

@app.route("/dashboard")
def dashboard():
    start_date = request.args.get('start_date', '2024-01-01')
    end_date = request.args.get('end_date', '2024-01-31')
    
    unique_id = int(time.time())
    
    result = generate_dashboard_data(start_date, end_date, unique_id)
    
    if result:
        graph1_url, graph2_url = result
        with open('src/dashboard.html') as f:
            template_string = f.read()
        return render_template_string(template_string, graph1_url=graph1_url, graph2_url=graph2_url)
    else:
        return "Error generating dashboard data. Please check the logs.", 500

def main():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

if __name__ == "__main__":
    main()
