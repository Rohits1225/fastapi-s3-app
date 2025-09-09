from fastapi import FastAPI, File, UploadFile
import boto3
import os

app = FastAPI()

# S3 Configuration
S3_BUCKET = os.getenv("S3_BUCKET", "rohit-fastapi-task1")
REGION = os.getenv("AWS_REGION", "ap-south-1")

s3_client = boto3.client("s3", region_name=REGION)

@app.get("/")
def home():
    return {"message": "FastAPI + ECS + S3 app is running!!!!!!"}

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    try:
        # Save file temporarily
        file_content = await file.read()
        file_name = file.filename

        # Upload to S3
        s3_client.put_object(
            Bucket=S3_BUCKET,
            Key=file_name,
            Body=file_content
        )
        return {"status": "success", "filename": file_name}
    except Exception as e:
        return {"status": "error", "message": str(e)}

# @app.get("/read/{filename}")
# def read_file(filename: str):
#     try:
#         response = s3_client.get_object(Bucket=S3_BUCKET, Key=filename)
#         file_content = response["Body"].read().decode("utf-8")  # assuming text file
                
#         # Print file content in container logs (visible in ECS logs too)
#         print(f"\n---- File Content ({filename}) ----\n{file_content}\n-------------------------------\n")
#         return {
#             "status": "success",
#             "filename": filename,
#             "content": file_content
#         }
#     except Exception as e:
#         return {"status": "error", "message": str(e)}
