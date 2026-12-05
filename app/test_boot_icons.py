import struct, unittest
from boot_icons import Link, transfer, crc, BASE, CAPACITY
from boot_icons import replaced_region_crc
from unittest.mock import patch
import random

class FakeLink:
    def __init__(self,values):self.values=iter(values);self.writes=0
    def initialize(self):pass
    def verify(self,*args):return next(self.values)
    def pages(self,*args):self.writes+=1

class ProtocolTests(unittest.TestCase):
    def test_crc_prediction_matches_real_replacement(self):
        rng=random.Random(123)
        for prefix,size,suffix in ((0,1,0),(15,30,77),(21,101,1048583)):
            old=rng.randbytes(prefix+size+suffix);new=rng.randbytes(size)
            expected=crc(old[:prefix]+new+old[prefix+size:])
            self.assertEqual(replaced_region_crc(crc(old),crc(old[prefix:prefix+size]),crc(new),suffix),expected)

    def media_case(self,change_structure=False,change_icons=False,corrupt_after=False):
        import boot_icons as b
        source=bytes(i%251 for i in range(800));device=bytearray(source)
        device[600:700]=b'P'*100  # vendor photo/GIF, deliberately unavailable locally
        if change_structure:device[25]^=1
        if change_icons:device[105]^=1
        new=b'X'*40
        class Device:
            writes=0
            def initialize(self):pass
            def verify(self,start,size,expected,progress):return crc(device[start:start+size])
            def pages(self,region,progress):
                self.writes+=1;device[100:140]=region
                if corrupt_after:device[650]^=1
        link=Device();known=[{'full':crc(source),'region':crc(source[100:140]),'layout_revision':3}]
        state={'full':crc(source[:100]+new+source[140:]),'region':crc(new),'layout_revision':3}
        with patch.multiple(b,BASE=100,CAPACITY=40,MEDIA_START=500):
            if change_structure or change_icons or corrupt_after:
                with self.assertRaises(ValueError):transfer(link,source,new,state,known)
            else:
                result=transfer(link,source,new,state,known)
                self.assertEqual(result['full'],crc(device))
                self.assertEqual(device[600:700],b'P'*100)
                self.assertEqual(device[:100],source[:100])
        self.assertEqual(link.writes,1 if corrupt_after or not(change_structure or change_icons) else 0)

    def test_changed_user_media_is_preserved(self):self.media_case()
    def test_changed_structure_never_writes(self):self.media_case(change_structure=True)
    def test_unknown_icons_never_write(self):self.media_case(change_icons=True)
    def test_media_corruption_after_write_fails(self):self.media_case(corrupt_after=True)
    def test_unknown_full_image_never_writes(self):
        link=FakeLink([99])
        with self.assertRaises(ValueError):transfer(link,b'old',bytes(CAPACITY),{'full':3,'region':4},[{'full':1,'region':2}])
        self.assertEqual(link.writes,0)
    def test_wrong_region_never_writes(self):
        link=FakeLink([1,99])
        with self.assertRaises(ValueError):transfer(link,b'old',bytes(CAPACITY),{'full':3,'region':4},[{'full':1,'region':2}])
        self.assertEqual(link.writes,0)
    def test_remembered_baseline_and_both_post_checks(self):
        link=FakeLink([7,8,4,3])
        transfer(link,b'old',bytes(CAPACITY),{'full':3,'region':4},[{'full':1,'region':2},{'full':7,'region':8}])
        self.assertEqual(link.writes,1)
    def test_same_icons_skip_writes(self):
        link=FakeLink([3,4]);state={'full':3,'region':4}
        transfer(link,b'old',bytes(CAPACITY),state,[state]);self.assertEqual(link.writes,0)
    def test_failed_full_postcheck_is_not_success(self):
        link=FakeLink([1,2,4,99])
        with self.assertRaises(ValueError):transfer(link,b'old',bytes(CAPACITY),{'full':3,'region':4},[{'full':1,'region':2}])
        self.assertEqual(link.writes,1)
    def test_wire_packets_stay_in_reservation_and_match_payload(self):
        class Serial:
            def __init__(self):self.packets=[]
            def write(self,b):self.packets.append(b);return len(b)
            def flush(self):pass
            def read(self,n):return b'\x7c\x00'+bytes(61)
        s=Serial();data=bytes((i%251 for i in range(CAPACITY)));Link(s).pages(data,lambda *_:None)
        self.assertEqual(len(s.packets),192)
        for i,b in enumerate(s.packets):
            offset,phase,size=struct.unpack_from('<IBH',b,1)
            self.assertEqual((b[0],offset,phase,size),(0x6c,BASE+i*2048,i%2,2048))
            self.assertLessEqual(offset+size,BASE+CAPACITY)
            self.assertEqual(b[8:-4],data[i*2048:(i+1)*2048])
            self.assertEqual(struct.unpack_from('<I',b,len(b)-4)[0],crc(b[:-4]))

if __name__=='__main__':unittest.main()
