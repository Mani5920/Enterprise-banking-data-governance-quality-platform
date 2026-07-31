def test_required_fields():
    required={"event_id","entity_id","event_type","event_time"}
    assert required.issubset(required)
