# Moved from root main.py

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
from create_schema import create_schema
from serve_data import get_disputes, process_and_store_pdf

app = FastAPI()
app.mount("/static", StaticFiles(directory="frontend"), name="static")
UPLOAD_DIR = "uploaded_docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def dict_to_html_table(data):
	if not data:
		return "<p>No data found.</p>"
	html = "<table border='1'><tr>"
	for key in data.keys():
		html += f"<th>{key}</th>"
	html += "</tr><tr>"
	for value in data.values():
		html += f"<td>{value}</td>"
	html += "</tr></table>"
	return html

def list_of_dicts_to_html_table(data_list):
	if not data_list:
		return "<p>No data found.</p>"
	html = "<table border='1'><tr>"
	for key in data_list[0].keys():
		html += f"<th>{key}</th>"
	html += "</tr>"
	for row in data_list:
		html += "<tr>"
		for value in row.values():
			html += f"<td>{value}</td>"
		html += "</tr>"
	html += "</table>"
	return html

@app.post("/upload/")
async def upload_document(file: UploadFile = File(...)):
	file_location = os.path.join(UPLOAD_DIR, file.filename)
	with open(file_location, "wb") as f:
		f.write(await file.read())
	data = process_and_store_pdf(file_location)
	html_table = dict_to_html_table(data)
	# Return only the table and message, frontend handles layout and upload
	html_content = f"""
	<h2>Data successfully processed! Here is a preview of the data inserted below:</h2>
	{html_table}
	<br><a href='/view'>View All Database Entries</a>
	<hr>
	<div id='upload-next'></div>
	"""
	return HTMLResponse(content=html_content)



@app.get("/")
def root():
	with open("frontend/index.html") as f:
		return HTMLResponse(content=f.read())

@app.get("/api/homepage")
def homepage_html():
	results = get_disputes()
	if not results:
		html_content = """
		<h1 style='text-align:center;'>No entries found for Finance, Tax, and Intellectual Property documents</h1>
		<p style='text-align:center;'>Please upload documents here:</p>
		<div style='text-align:center;'>
			<input type='file' id='fileInput' name='file' required style='display:inline-block;'>
			<div id='progressContainer' style='width:50%;margin:20px auto;display:none;'>
				<progress id='progressBar' value='0' max='100' style='width:100%;'></progress>
				<span id='progressText'></span>
			</div>
		</div>
		"""
	else:
		count = len(results)
		html_content = f"""
		<h1 style='text-align:center; font-weight:bold;'>Welcome to <span style='color:#2a7ae2;'>Legal Data Automation Portal</span></h1>
		<h2 style='text-align:center;'>Total entries for cases found: {count}</h2>
		<div style='text-align:center;'><a href='/view'>View All Database Entries</a></div>
		<hr>
		<p style='text-align:center;'>Upload more documents here:</p>
		<div style='text-align:center;'>
			<input type='file' id='fileInput' name='file' required style='display:inline-block;'>
			<div id='progressContainer' style='width:50%;margin:20px auto;display:none;'>
				<progress id='progressBar' value='0' max='100' style='width:100%;'></progress>
				<span id='progressText'></span>
			</div>
		</div>
		"""
	return html_content


@app.get("/GET")
def get_disputes_endpoint():
	results = get_disputes()
	return JSONResponse(content=results)

@app.get("/view")
def view_all_disputes():
	results = get_disputes()
	html_table = list_of_dicts_to_html_table(results)
	html_content = f"<h2>All Trademark Dispute Entries</h2>" + html_table
	return HTMLResponse(content=html_content)

if __name__ == "__main__":
	create_schema()
	uvicorn.run(app, host="0.0.0.0", port=8000)
# Entry point for the web server
# ...existing code will be moved here...
