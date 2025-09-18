from generator.data_generator import generate_test_data

def test_generate():
    data = generate_test_data(5)
    assert len(data) == 5
    assert 'name' in data[0]
