from fastapi.responses import HTMLResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from age_from_file import parse_line, describe_person

app = FastAPI()

class PersonInput(BaseModel):
	name: str
	birth_year: int
	
	
class PersonOutput(BaseModel):
	description: str
	
@app.post("/describe", response_model=PersonOutput)
def describe_person_api(person: PersonInput):
	try:
		result = describe_person(person.name, person.birth_year)
		return PersonOutput(description=result)
	except Exception as e:
		raise HTTPException(status_code=400, detail=str(e))
		
@app.get("/", response_class=HTMLResponse)
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Age Checker</title>
    </head>
    <body>
        <h1>Age Checker</h1>

        <form id="personForm">
            <label>
                Name:
                <input type="text" id="name" required>
            </label>
            <br><br>

            <label>
                Birth Year:
                <input type="number" id="birth_year" required>
            </label>
            <br><br>

            <button type="submit">Check</button>
        </form>

        <p id="result"></p>

        <script>
            const form = document.getElementById("personForm");
            const result = document.getElementById("result");

            form.addEventListener("submit", async (e) => {
                e.preventDefault();

                const name = document.getElementById("name").value;
                const birthYear = parseInt(
                    document.getElementById("birth_year").value
                );

                const response = await fetch("/describe", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        name: name,
                        birth_year: birthYear
                    })
                });

                const data = await response.json();

                if (response.ok) {
                    result.textContent = data.description;
                } else {
                    result.textContent = "Error: " + data.detail;
                }
            });
        </script>
    </body>
    </html>
    """