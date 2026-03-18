from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from auth import SECRET_KEY, ALGORITHM

outh2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def verify_token(token: str = Depends(outh2_scheme)):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        username = payload.get("sub")

        if username is None:
            raise HTTPException(status_code=401, detail="Invalid Token")
        
        return username
    
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid Token")