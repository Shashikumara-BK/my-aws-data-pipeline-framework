def test_sample_data_exists(tmp_path):
    p = tmp_path / 'sample.csv'
    p.write_text('id,name,value\n1,a,1')
    assert p.exists()
