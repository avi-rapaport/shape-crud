from fastapi import FastAPI, Request, HTTPException, status
from shape_manager import ShapeManager
from shape import Shape
from fastapi.responses import JSONResponse

manager = ShapeManager()

app = FastAPI()


@app.exception_handler(Exception)
async def exceptions_handler(req: Request, exc: Exception):
    if isinstance(exc, (HTTPException)):
        raise exc

    elif isinstance(exc, (ValueError, TypeError)):
        return JSONResponse(
            status_code=422,
            content={
                "status": "validation_error",
                "message": "The data provided does not match the required format.",
                "details": str(exc),
            },
        )
    return JSONResponse(
        status_code=500, content={"status": "error", "message": "Internal server error"}
    )


@app.get("/shapes")
def get_all_shapes():
    shapes = [shape.to_dict() for shape in manager.shapes]
    return shapes


@app.get("/shapes/{id}")
def get_shape_by_id(id: int):
    shapes = [shape.to_dict() for shape in manager.shapes]
    for shape in shapes:
        if shape["id"] == id:
            return shape
    raise HTTPException(404, f"shape with id {id} not found!")


@app.post("/shapes", status_code=201)
def create_shape(new_shape: dict):
    for object in manager.shapes:
        if object.id == new_shape["id"]:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"shape with id {new_shape["id"]} already exist!",
            )
    shape_obj = manager.format_to_object(new_shape)
    if shape_obj:
        manager.create_shape(shape_obj)
    manager.save_to_json()
    return {"message": "shape created successfully!"}


@app.put("/shapes/{id}")
def update_shape(id: int, updated_shape: dict):
    for object in manager.shapes:
        if object.id == id:
            print("shape found")
            object.shape_update(**updated_shape)
            manager.save_to_json()
            return {"message": "shape updated successfully!"}
    raise HTTPException(404, f"soldier with id {id} not found!")


@app.delete("/shapes/{id}")
def delete_shape(id: int):
    for object in manager.shapes:
        if object.id == id:
            print("shape found")
            manager.shapes.remove(object)
            print(f"Shape {id} deleted successfully.")
            manager.save_to_json()
            return {"message": "shape deleted successfully!"}
    raise HTTPException(404, f"soldier with id {id} not found!")
