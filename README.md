## Prerequisites

- Python 3.12+
- `pip` (Python package manager)


## Setup Instructions

### 1. Create a Virtual Environment

```python3 -m venv vir_env```

### 2. Activate the Virtual Environment
#### On Linux/macOS
```source vir_env/bin/activate```

#### On Windows (PowerShell)
```.\vir_env\Scripts\Activate.ps1```

### 3. Install Dependencies
```pip install fastapi fastapi[standard]```

### 4. Run the Development Server
```fastapi dev app.py```

### 5. Access the API
Open your browser and visit the interactive Swagger UI:
http://127.0.0.1:8000/docs
