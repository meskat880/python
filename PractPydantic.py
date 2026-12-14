from pydantic import BaseModel, ValidationError
# Step1:Define the Model
class SiteResult(BaseModel):
    url: str
    status_code: int
    load_time_ms: float
    is_ok: bool = True
    error_message: str | None = None

# Step2:Test Coercion & Serialization
s1=SiteResult(url="www.idc.com",status_code="200",load_time_ms="142.5") 
# print(s1.model_dump_json(indent=2))
# print(s1.status_code)
# print(type(s1.status_code))

# Step 3:Catch Bad External Data Cleanly

def parse_site(raw_data: dict) -> SiteResult | None:
    try:
        return SiteResult.model_validate(raw_data)
    except ValidationError as err:
        print(err)
        return None

good_payload = {
    "url": "https://example.com",
    "status_code": "200",
    "load_time_ms": 120.4,
}

bad_payload = {
    "status_code": "not_a_number",
    "load_time_ms": "fast",
    # notice "url" is missing!
}
# print(parse_site(good_payload))
# print(parse_site(bad_payload))



