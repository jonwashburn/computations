import unittest
import check_paper as c

class Attacks(unittest.TestCase):
    def test_text(self):
        text=c.source.read_text()
        x,y=c.table()
        for old,new in [(x+"\n"+y,y+"\n"+x),("4/5$ &","5/4$ &"),("2W)","-2W)"),
                        ("M^2=\\det P>0","M^2=\\det P<0"),("1/2$ &","0.50$ &"),
                        ("3&4","3&-4")]:
            with self.subTest(change=new):
                assert old in text
                with self.assertRaises(AssertionError):
                    c.audit(text.replace(old,new))
    def test_boundary(self):
        for b in (0,-1):
            with self.assertRaises(AssertionError):
                c.check(c.rows,c.Q(b))
        with self.assertRaises(AssertionError):
            c.check(((1,0),(2,0)),c.Q(1))
        with self.assertRaises(AssertionError):
            c.free(((1,0),(2,0)),0,1)
