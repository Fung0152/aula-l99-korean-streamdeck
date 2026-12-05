import unittest
from screen_resume import ResumeState, PAGE_29

class ResumeTests(unittest.TestCase):
    def test_home_sleep_does_not_enter_deck(self):
        s=ResumeState()
        self.assertIsNone(s.observe(False,False,0))
        self.assertIsNone(s.observe(True,False,10))
        self.assertIsNone(s.observe(True,False,20))

    def test_suspend_then_settle_then_one_attempt(self):
        s=ResumeState();s.enter(True)
        self.assertEqual(s.observe(False,True,0),'suspend')
        self.assertIsNone(s.observe(False,False,1))
        self.assertIsNone(s.observe(True,False,2))
        self.assertIsNone(s.observe(True,False,3.9))
        self.assertEqual(s.observe(True,False,4),'restore')
        self.assertIsNone(s.observe(True,False,50))

    def test_back_cancels_pending_restore(self):
        s=ResumeState();s.enter(True);s.observe(False,True,0);s.cancel()
        self.assertIsNone(s.observe(True,False,2))
        self.assertIsNone(s.observe(True,False,8))

    def test_usb_bounce_restarts_settle_period(self):
        s=ResumeState();s.enter(True);s.observe(False,True,0)
        s.observe(True,False,1);s.observe(False,False,2)
        self.assertIsNone(s.observe(True,False,3))
        self.assertIsNone(s.observe(True,False,4))
        self.assertEqual(s.observe(True,False,5),'restore')

    def test_success_clears_intent(self):
        s=ResumeState();s.enter(True);s.observe(False,True,0);s.restored()
        self.assertFalse(s.pending)
        self.assertIsNone(s.observe(True,False,10))

    def test_only_verified_volatile_command(self):
        self.assertEqual(PAGE_29,bytes.fromhex('5aa507107000001d3f0a'))

    def test_wireless_entry_keeps_shortcuts_active_without_usb(self):
        s=ResumeState();s.enter(False)
        for now in (0,.25,1,60,120):
            self.assertIsNone(s.observe(False,True,now))
        self.assertFalse(s.pending)

    def test_usb_appearance_does_not_take_over_wireless_session(self):
        s=ResumeState();s.enter(False)
        self.assertIsNone(s.observe(True,True,0))
        self.assertIsNone(s.observe(False,True,1))

    def test_explicit_wireless_reentry_cancels_wired_resume(self):
        s=ResumeState();s.enter(True);s.observe(False,True,0)
        s.enter(False)
        self.assertFalse(s.pending)
        self.assertIsNone(s.observe(False,True,5))

    def test_second_wired_sleep_still_suspends(self):
        s=ResumeState();s.enter(True);s.observe(False,True,0);s.restored()
        self.assertEqual(s.observe(False,True,10),'suspend')

if __name__=='__main__':unittest.main()
