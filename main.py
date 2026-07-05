from fastapi import FastAPI, HTTPException
from typing import List
# Import the schemas we just made in schemas.py
from schemas import GigCreate, GigResponse

app = FastAPI(title="GigHub Freelance Gigs API - C027-01-0869/2024 (Path A)")
# An in-memory storage list acting as our temporary database
gigs_db = [
    {"id": 1, "title": "Build a React Portfolio", "description": "Need a clean developer portfolio layout.", "category": "Web Dev", "budget": 150.0},
    {"id": 2, "title": "Mobile App UI Design", "description": "Figma layouts for a fitness tracking app.", "category": "Design", "budget": 300.0}
]

@app.get("/")
def read_root():
    return {"message": "Welcome to GigHub Path A! Use /docs to manage your Tech & Design gigs."}

# 1. GET ALL GIGS (Returns our list of gigs matching the response format)
@app.get("/gigs", response_model=List[GigResponse])
def get_gigs():
    return gigs_db

# 2. CREATE A NEW GIG (Uses Pydantic to instantly screen incoming user data)
@app.get("/gigs", response_model=List[GigResponse])
def get_gigs():
    return gigs_db

@app.post("/gigs", response_model=GigResponse, status_code=201)
def create_gig(gig: GigCreate):
    # Auto-increment the ID based on the last item in our database
    new_id = gigs_db[-1]["id"] + 1 if gigs_db else 1
    
    # Convert the validated Pydantic data into a standard Python dictionary
    gig_data = gig.model_dump()
    gig_data["id"] = new_id
    
    # Add it to our mock database list
    gigs_db.append(gig_data)
    return gig_data
