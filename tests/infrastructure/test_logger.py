from infrastructure.logger import Logger

def test_logger_methods_exist():
    logger = Logger()
    assert hasattr(logger, "log_move")
    assert hasattr(logger, "log_result")
