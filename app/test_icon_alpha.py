import struct, unittest
from PIL import Image
from icons import recover_alpha, get_icon
from firmware import tile, encode_icon

class TransparencyTests(unittest.TestCase):
    def test_white_foreground_survives_unmatting(self):
        source=Image.new('RGBA',(3,1))
        source.putdata([(0,0,0,0),(255,255,255,255),(40,120,200,128)])
        black=Image.alpha_composite(Image.new('RGBA',source.size,'black'),source)
        white=Image.alpha_composite(Image.new('RGBA',source.size,'white'),source)
        restored=recover_alpha(black,white)
        self.assertEqual(restored.getpixel((0,0)),(0,0,0,0))
        self.assertEqual(restored.getpixel((1,0)),(255,255,255,255))
        for a,b in zip(restored.getpixel((2,0)),source.getpixel((2,0))):
            self.assertLessEqual(abs(a-b),1)

    def test_custom_png_keeps_transparency_and_white_logo(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'icon.png'
            im=Image.new('RGBA',(16,16),'white');im.putpixel((0,0),(0,0,0,0));im.save(path)
            icon=get_icon({'icon':str(path)})
            self.assertEqual(icon.getpixel((0,0))[3],0)
            self.assertEqual(icon.getpixel((32,32)),(255,255,255,255))

    def test_atlas_encodes_transparent_padding_and_opaque_label(self):
        image=tile({'name':'GPT','target':''},Image.new('RGBA',(64,64),(0,0,0,0)))
        encoded=encode_icon(image)
        self.assertEqual(struct.unpack_from('<H',encoded,0)[0]>>12,0)
        words=struct.unpack('<'+str(60*69)+'H',encoded)
        self.assertTrue(any(word>>12==15 for word in words[53*60:]))
        self.assertTrue(all(word>>12==0 for word in words[:53*60]))

if __name__=='__main__':unittest.main()
