import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_data import check_detail

class Quality(unittest.TestCase):
    r=dict(app_id='1',is_free='',price_current='',total_reviews='3',positive_reviews='2',negative_reviews='1',positive_rate='0.666667')
    def test_rounding(self):
        check_detail([self.r])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            check_detail([self.r,self.r])
    def test_zero(self):
        r=dict(self.r,total_reviews='0',positive_reviews='0',negative_reviews='0',positive_rate='')
        check_detail([r])
        with self.assertRaises(ValueError):
            check_detail([dict(r,positive_rate='0')])
    def test_sum(self):
        with self.assertRaises(ValueError):
            check_detail([dict(self.r,total_reviews='5')])
    def test_region(self):
        with self.assertRaises(ValueError):
            check_detail([dict(self.r,price_current='100',currency='USD',price_region='US')])
    def test_missing(self):
        with self.assertRaises(ValueError):
            check_detail([dict(self.r,total_reviews='')])
