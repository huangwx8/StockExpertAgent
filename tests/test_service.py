import unittest
from service.protocol import do_generate_report


class TestServiceFunctions(unittest.TestCase):
    def test_do_generate_report(self):
        print("Testing do_generate_report...")
        result = do_generate_report("VRT")
        print(result)


if __name__ == "__main__":
    unittest.main()
