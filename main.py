from fastapi import FastAPI, Depends,HTTPException, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
import models
from models import movies
from typing import Annotated,Literal
from database import engine, SessionLocal
from  fastapi.responses import JSONResponse
from typing import Optional
# from router import auth


app = FastAPI()



class moviePyd(BaseModel):
   
        id : int
        title: str            
        director: str
        genre: Literal["action", "comedy", "drama", "thriller"]
        duration: int
        rating: float = Field(gt=0, le=10)

class movieUpdate(BaseModel):
    title: Optional[str] = Field(default=None)
    director: Optional[str] = Field(default=None)
    genre: Optional[Literal["action", "comedy", "drama", "thriller"]] = Field(default=None)
    duration: Optional[int] = Field(default=None)
    rating: Optional[float] = Field(gt=0, le=10)
    
models.Base.metadata.create_all(bind=engine)
# app.include_router(auth.router)



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


@app.get("/movies")
def read_movieTable(db: db_dependency):
    return db.query(movies).all()

@app.get("/movie/{movie_id}")
def read_specificmovies(db: db_dependency,   movie_id: int):
    spesific_movie = db.query(movies).filter(movies.id == movie_id).first()
    if spesific_movie is not None:
        return spesific_movie
    else:
         raise HTTPException(status_code=404, detail= ' movie ID not found , Please try again ')


@app.get("/movies/sort")
def view_sorted_students(
    db: db_dependency, 
    sorted_by: str = Query(..., description="sort in the basis of rating, movie duration"), 
    order: str = Query('asc', description="choose order : asc or desc")
):
    valid_fields = ["rating", "duration"]


    if sorted_by not in valid_fields:
        raise HTTPException(status_code=404, detail=f'Invalid fields, select from {valid_fields}')
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=404, detail="choose between asc or desc")

    
    data = db.query(movies).all()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(data, key=lambda x: getattr(x, sorted_by), reverse=sort_order)
    return sorted_data



@app.post('/create_movies')
def create_movie(db: db_dependency, movie_request: moviePyd):
    movie_model = movies(**movie_request.model_dump())
    
    db.add(movie_model)
    db.commit()
    return  JSONResponse( status_code= 201, content={'messge' : " movie created succesfully "})

 
@app.put('/movies/{movie_id}')
def update_movieTable(db : db_dependency, movie_id : int, update_movie : movieUpdate):
    movie = db.query(movies).filter(movies.id == movie_id).first()
    if movie is None:
        raise HTTPException(status_code=404, detail='movie not found')

    update_data = update_movie.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(movie, key, value)

    db.add(movie)
    db.commit()

    return JSONResponse(status_code=200, content={'message' : 'movie updated successfully'})


@app.delete('/movies/{movie_id}')
def update_movieTable(db : db_dependency, movie_id : int):

    movie = db.query(movies).filter(movies.id == movie_id).first()
    if movie is None:
        raise HTTPException(status_code=404, detail='To do not found')

    db.query(movies).filter(movies.id == movie_id).delete()

    db.commit()
    return JSONResponse(status_code=200, content={'message' : 'movie deleted successfully'})
