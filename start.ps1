Write-Host "Starting Sporacle Backend and Frontend..." -ForegroundColor Green

# Start Backend
Write-Host "Starting backend in new window..."
Start-Process powershell.exe -ArgumentList "-NoExit", "-Command", "cd backend; py -m pip install -r requirements.txt; py -m uvicorn main:app --reload --port 8000"

# Start Frontend
Write-Host "Starting frontend in new window..."
Start-Process powershell.exe -ArgumentList "-NoExit", "-Command", "cd frontend; npm install; npm run dev"

Write-Host ""
Write-Host "Both servers are starting in new windows!" -ForegroundColor Yellow
Write-Host "Backend API will be on http://localhost:8000"
Write-Host "Frontend will be on http://localhost:3000"
