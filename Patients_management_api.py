from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

# step 1: create a fastapi object 
app=FastAPI()

#step 4: Load the json format data
def load_data():
    with open("patients.json", "r") as f:
        data= json.load(f)
    return data

#step 2: Created a route for the root endpoint
@app.get("/")
def hello():
    return {"message": "Patients Management API"}

#step 3: Created a route for the about endpoint
@app.get("/about")
def get_about():
    return {"message": "This is a simple Patients Management API"}


#step 4: View endpoint creation
@app.get("/view")
def view():
    data=load_data()
    return data

#step 5: view specific patient details by path parameters
@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', example='P001')):
    #load all the patients
    data=load_data()
    #find the patient with the given ID
    if patient_id in data:
        return data[patient_id]
    #if no patient is found, a statement is given
    return HTTPException(status_code=404, detail="Patient not found")


#step 6: Adding Query parameter
@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), order: str = Query('asc', description='sort in asc or desc order')):

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order select between asc and desc')
    
    data = load_data()

    sort_order = True if order=='desc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data