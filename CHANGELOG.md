# v1.1.0

## v1.1.0 업데이트

- 2.4GHz에서 USB 화면 장치가 없다는 이유로 바로가기 입력이 해제되던 문제 수정. 홈에서 스트림덱에 다시 진입하면 사용합니다.
- 유선 USB 슬립 후 스트림덱 화면·입력 복원. 현재 시험 구현의 화면 제어 포트는 COM4이며 다른 포트는 자동 복원하지 않습니다.
- 투명 아이콘 추출과 ARGB4444 투명도 유지, 내부 아이콘 48→52픽셀 확대. 이미지 자체에 들어 있는 흰색은 제거하지 않습니다.
- 11개 항목이 모두 보이는 고정 창, 스크롤 제거, 초록색 진행 막대.
- 제조사 도구로 사진·GIF·배경을 바꿨더라도 고정 화면 구조와 기존 아이콘이 검증되면 해당 미디어를 보존하며 아이콘만 기록합니다. 전송 후 전체 CRC를 별도로 검증합니다.

**기존 사용자는 PC 앱만 교체해 무선 입력 수정을 사용할 수 있습니다.** 기존 앱을 완전 종료하고 새 ZIP을 별도 폴더에 풀어 실행하세요. 설정을 옮기려면 기존 `data/`를 새 실행 폴더로 복사하고 자동 시작을 새 위치에서 다시 체크합니다. 이름·아이콘 변경은 USB 모드에서 **아이콘 적용**, 최초 설치는 **펌웨어 적용**을 사용합니다.

**무선 제한:** 2.4GHz 입력은 사용자 실기기에서 확인했습니다. 블루투스는 미검증입니다. USB가 없는 무선에서는 화면 슬립·홈 복귀를 PC가 감지하지 못합니다. 슬립 후 홈→스트림덱으로 다시 진입하고, 물리 넘패드를 일반 입력에 쓰기 전에는 뒤로가기 또는 연결 끄기로 모드를 해제하세요. USB 화면이 연결된 채 무선 입력을 쓰는 조합은 모드를 구분하지 못할 수 있습니다. 업데이트는 USB 전용입니다.

**배경 공유 시험은 포함하지 않습니다.** 스트림덱 화면에 홈 배경을 연결하는 실험 파일·기기 통신 기록·개인 설정은 배포하지 않습니다. 24개 자동 검사를 통과했으며, 공개용 기본 설정 이미지 자체는 새로 기기에 기록해 재시험하지 않았습니다.


### v1.1.0 update

- Fix shortcuts being disabled in 2.4 GHz mode merely because the screen USB device is absent. Re-enter Stream Deck from Home after connecting.
- Restore the Stream Deck page and shortcuts after wired USB display sleep. This tested prototype is limited to the normal-mode COM4 screen port; other ports do not support automatic restoration.
- Preserve icon transparency, including Windows shell extraction; enlarge inner icons from 48 to 52 pixels. White pixels baked into an image are retained.
- Show all 11 rows in a fixed-size window without scrolling; use a green progress bar.
- Allow vendor-tool photo/GIF/background changes only after validating every fixed-layout range and the known icon region. Write only the icon reservation and independently verify the predicted whole-device CRC afterward.

**Existing users can use the wireless-input fix by replacing only the PC app.** Fully exit the old app, extract the new ZIP to a separate folder, optionally copy the old `data/` folder, and register startup again from the new location. Use Apply icons in USB mode for icon/name changes; Apply firmware is for the initial installation or full recovery.

**Wireless limits:** 2.4 GHz input was confirmed on the user's hardware; Bluetooth is untested. Without USB, the PC cannot detect display sleep or its return to Home. Re-enter Stream Deck after wake, and use Back or Disconnect before ordinary numpad typing. Wireless input with the USB screen still connected may not be distinguished from a wired session. Device updates require USB.

**The Home-background sharing experiment is excluded.** No experimental background patch, device traces or personal settings are distributed. All 24 automated checks passed. The newly generated factory-default release image has not itself undergone another hardware flash test.
