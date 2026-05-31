from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    
    try:
        filename = file.filename.lower()

        # ✅ Handle different file types
        if filename.endswith(".xlsx") or filename.endswith(".xls"):
            df = pd.read_excel(file.file)

        elif filename.endswith(".csv"):
            df = pd.read_csv(file.file)

        else:
            raise HTTPException(status_code=400, detail="Unsupported file format")

        # ✅ Extract columns
        columns = list(df.columns)

        return {
            "status": "success",
            "columns": columns,
            "rows": len(df)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))