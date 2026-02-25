from src.main import main

def test_output(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello from PythonPractice!" in captured.out