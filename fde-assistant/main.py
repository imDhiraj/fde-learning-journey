from fastapi import FastAPI, HTTPException , Depends
from pydantic import BaseModel , Field

app = FastAPI()

class Policy(BaseModel):
    
    id: int = Field(gt=0)
    title: str = Field(min_length=3, max_length=100)
    text: str = Field(min_length=10)

policies: list[Policy] = []

def get_policies():
    return policies

@app.get("/policies")
async def list_policies(store: list[Policy] = Depends(get_policies)):
    return store

@app.post("/policies")
async def add_policy(policy: Policy,store: list[Policy] = Depends(get_policies)):
    for p in  store:
       if(policy.id==p.id):
           raise HTTPException(status_code=400, detail="ID already exists")
    policies.append(policy)
    return policy
@app.get("/policies/count")
async def count_policies(store: list[Policy] = Depends(get_policies)):
    return {"count": len(store)}

@app.get("/policies/{policy_id}")
async def get_policy(policy_id: int, store: list[Policy] = Depends(get_policies)):
    for p in store:
        if p.id == policy_id:
            return p
    raise HTTPException(status_code=404, detail="Policy not found")



@app.put("/policies/{policy_id}")
async def update_policy(policy_id: int, updated: Policy,store: list[Policy] = Depends(get_policies)):
    for i, p in enumerate(store):
        if p.id == policy_id:
            store[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Policy not found")

@app.delete("/policies/{policy_id}")
async def delete_policy(policy_id: int,store: list[Policy] = Depends(get_policies)):
    for i, p in enumerate(store):
        if p.id == policy_id:
            store.pop(i)
            return {"deleted": policy_id}
    raise HTTPException(status_code=404, detail="Policy not found")


