import builtins
from unittest.mock import patch, mock_open
from async_2 import write_file


def test_write_file():
    m = mock_open()

    with patch.object(builtins, "open", m), patch("builtins.print") as mock_print:
        for i in range(3):
            write_file(i)

    expected_calls = [((f"async_2_files/file_{i}.txt", "w"),) for i in range(3)]
    m.assert_has_calls(expected_calls, any_order=True)

    for i in range(3):
        handle = m()
        handle.write.assert_any_call(str(i))

    for i in range(3):
        mock_print.assert_any_call(f"async_2_files/file_{i}.txt создан")
