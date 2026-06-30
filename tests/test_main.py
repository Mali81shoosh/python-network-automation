from my_python_project.main import main


def test_main_output(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello from my_python_project!" in captured.out
