# Moved from root serve_data.py
import sqlite3

DB_PATH = "trademark_disputes.db"

def get_disputes():
	conn = sqlite3.connect(DB_PATH)
	cursor = conn.cursor()
	cursor.execute("SELECT * FROM trademark_disputes")
	columns = [desc[0] for desc in cursor.description]
	results = [dict(zip(columns, row)) for row in cursor.fetchall()]
	conn.close()
	return results

import PyPDF2

def parse_fields(pdf_path):
	# Extract fillable form fields using PyPDF2
	with open(pdf_path, "rb") as f:
		reader = PyPDF2.PdfReader(f)
		fields = reader.get_fields()
		# Map internal field names to db keys
		field_map = {
			"Docket.Num": "docket_no",
			"Filed.Date": "date_filed",
			"Court.Location": "district_court",
			"Plain.Name": "plaintiff",
			"Def.Name": "defendant",
			"PatorTrade.Num.1": "patent_or_trademark_no",
			"PatorTrade.Date.1": "date_of_patent_or_trademark",
			"PatorTrade.Hold.1": "holder_of_patent_or_trademark",
			"Inc.Date": "date_included",
			"Included": "included_by",
			"Dec.Judge": "decision_judgement",
			"Clerk.Sign": "clerk",
			"DeputyClerk.Sign": "deputy_clerk",
			"Officer.Date": "date"
		}
		data = {v: "" for v in field_map.values()}
		if fields:
			for k, v in fields.items():
				key = k.strip()
				if key in field_map:
					if key == "Included":
						selected = v.get('/V', '')
						kids = v.get('/Kids', [])
						label = ""
						selected_clean = str(selected).lstrip('/')
						for kid in kids:
							kid_obj = kid.get_object()
							export_val = kid_obj.get('/V', '') or kid_obj.get('/AS', '')
							export_val_clean = str(export_val).lstrip('/')
							if export_val_clean == selected_clean:
								label = kid_obj.get('/TU', '') or kid_obj.get('/Opt', '') or selected_clean
								break
						data[field_map[key]] = label if label else selected_clean
					else:
						val = v.get('/V', '')
						data[field_map[key]] = val.strip() if isinstance(val, str) else val
		return data

def process_and_store_pdf(pdf_path):
	data = parse_fields(pdf_path)
	# Check if any field has a non-empty value
	if not any(data.values()):
		return {"error": "No data extracted from the PDF. Please upload a valid filled form."}
	conn = sqlite3.connect(DB_PATH)
	cursor = conn.cursor()
	cursor.execute("""
		INSERT INTO trademark_disputes (
			docket_no, date_filed, district_court, plaintiff, defendant,
			patent_or_trademark_no, date_of_patent_or_trademark, holder_of_patent_or_trademark,
			date_included, included_by, decision_judgement, clerk, deputy_clerk, date
		) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
	""", (
		data["docket_no"], data["date_filed"], data["district_court"], data["plaintiff"], data["defendant"],
		data["patent_or_trademark_no"], data["date_of_patent_or_trademark"], data["holder_of_patent_or_trademark"],
		data["date_included"], data["included_by"], data["decision_judgement"], data["clerk"], data["deputy_clerk"], data["date"]
	))
	conn.commit()
	conn.close()
	return data
# Data extraction and database logic
# ...existing code will be moved here...
