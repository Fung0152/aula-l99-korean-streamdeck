# AULA L99 Keyboard — Korean Localization & Stream Deck Mod

### 독거미 AULA L99 한글화 및 스트림덱 모드 추가

## AI 개발 안내 및 총 토큰 사용량

**이 프로그램은 GPT SOL 6.1을 사용해 작성되었습니다. GitHub 소개와 문서도 GPT로 작성했습니다.**

코드를 GPT와 함께 작성했으므로, 적용할 때도 GPT와 코드·파일 해시·기기 연결을 검토하며 진행하는 방식을 권장합니다. AI 안내가 모든 하드웨어의 호환성을 보장하지는 않습니다.

이 프로젝트 개발 대화의 로컬 사용량 기록에서 확인한 **총 누적 사용량은 285,153,587 토큰**입니다.

| 항목 | 토큰 수 |
|---|---:|
| 입력 (캐시 포함) | 284,767,832 |
| 입력 중 캐시 재사용 | 282,533,632 |
| 입력 중 캐시 외 부분 | 2,234,200 |
| 출력 | 385,755 |
| **총 사용량 (입력 + 출력)** | **285,153,587** |

기준: **2026-11-14 13:58:50 KST**. 이후 대화와 수정에 사용되는 토큰은 포함하지 않은 스냅샷입니다. 캐시는 입력에 이미 포함되므로 총량에 다시 더하지 않습니다. 반복 전달된 문맥·캐시를 포함한 처리량이며 새로 작성한 글의 분량이나 비용을 뜻하지 않습니다. 원본 대화·사용량 로그·개인정보는 게시하지 않습니다.

Windows 편집기와 AULA L99 디스플레이용 통합 화면 리소스입니다. 중국어 메뉴를 한국어로 바꾸고, 홈 화면에 스트림덱 진입 버튼과 11개의 사용자 바로가기, 뒤로가기를 추가합니다. 영문 메뉴는 유지하며 스트림덱 영역의 한글·영문 이름은 픽셀 글꼴로 표시합니다.

**v1.1.0 시험용 배포.** 이전 한글화 전용 게시본·작업 이력은 포함하지 않습니다. 이 저장소는 통합 프로그램과 기본 설정으로 다시 생성한 화면 파일만 다룹니다.

## v1.1.0 업데이트

- 2.4GHz에서 USB 화면 장치가 없다는 이유로 바로가기 입력이 해제되던 문제 수정. 홈에서 스트림덱에 다시 진입하면 사용합니다.
- 유선 USB 슬립 후 스트림덱 화면·입력 복원. 현재 시험 구현의 화면 제어 포트는 COM4이며 다른 포트는 자동 복원하지 않습니다.
- 투명 아이콘 추출과 ARGB4444 투명도 유지, 내부 아이콘 48→52픽셀 확대. 이미지 자체에 들어 있는 흰색은 제거하지 않습니다.
- 11개 항목이 모두 보이는 고정 창, 스크롤 제거, 초록색 진행 막대.
- 제조사 도구로 사진·GIF·배경을 바꿨더라도 고정 화면 구조와 기존 아이콘이 검증되면 해당 미디어를 보존하며 아이콘만 기록합니다. 전송 후 전체 CRC를 별도로 검증합니다.

**기존 사용자는 PC 앱만 교체해 무선 입력 수정을 사용할 수 있습니다.** 기존 앱을 완전 종료하고 새 ZIP을 별도 폴더에 풀어 실행하세요. 설정을 옮기려면 기존 `data/`를 새 실행 폴더로 복사하고 자동 시작을 새 위치에서 다시 체크합니다. 이름·아이콘 변경은 USB 모드에서 **아이콘 적용**, 최초 설치는 **펌웨어 적용**을 사용합니다.

**무선 제한:** 2.4GHz 입력은 사용자 실기기에서 확인했습니다. 블루투스는 미검증입니다. USB가 없는 무선에서는 화면 슬립·홈 복귀를 PC가 감지하지 못합니다. 슬립 후 홈→스트림덱으로 다시 진입하고, 물리 넘패드를 일반 입력에 쓰기 전에는 뒤로가기 또는 연결 끄기로 모드를 해제하세요. USB 화면이 연결된 채 무선 입력을 쓰는 조합은 모드를 구분하지 못할 수 있습니다. 업데이트는 USB 전용입니다.

**배경 공유 시험은 포함하지 않습니다.** 스트림덱 화면에 홈 배경을 연결하는 실험 파일·기기 통신 기록·개인 설정은 배포하지 않습니다. 24개 자동 검사를 통과했으며, 공개용 기본 설정 이미지 자체는 새로 기기에 기록해 재시험하지 않았습니다.

## 실기기 및 프로그램 화면 / Photos & Screenshots

공개용 사진은 EXIF 등 메타데이터를 제거했고, 프로그램 화면의 개인 경로는 가렸습니다. 실기기 사진은 사용자가 구성한 바로가기 예시이며 배포 기본 설정과는 다를 수 있습니다.

Metadata was removed from the published images, and personal paths were redacted in the editor screenshot. Device photos show a user's shortcut configuration, which may differ from the distribution defaults.

| 홈 화면 / Home | 스트림덱 / Stream Deck |
|---|---|
| <img src="docs/screenshots/home-screen.jpg" alt="AULA L99 Korean home screen" width="420"> | <img src="docs/screenshots/streamdeck-screen.jpg" alt="AULA L99 Stream Deck shortcuts" width="420"> |

| 한글 설정 / Korean Settings | 기기 정보 / Device Information |
|---|---|
| <img src="docs/screenshots/settings-screen.jpg" alt="Korean settings menu" width="420"> | <img src="docs/screenshots/device-info.jpg" alt="AULA L99 V1.29 device information" width="420"> |

### Windows 편집기 / Windows Editor

<img src="docs/screenshots/editor-screenshot.png" alt="L99 Stream Deck Windows editor; personal paths redacted" width="680">

## 주요 기능

- 파일·폴더·프로그램·바로가기 또는 HTTP/HTTPS 주소 실행
- 11개 버튼의 이름과 아이콘 편집, Windows 기본 아이콘 추출, 사용자 이미지 지정
- 한글화·스트림덱·글꼴·아이콘을 함께 적용하는 **펌웨어 적용**
- 전용 영역 384KB만 기록하는 **아이콘 적용** 및 적용 전후 CRC 검증
- 앱 실행 시 자동 연결, 적용 후 연결 복귀, 트레이 이동과 완전 종료 선택
- 선택 가능한 Windows 로그인 시 자동 시작

## 사용 방법

**권장 실행 순서:** 압축 풀기 → USB 모드·NumLock 확인 → 프로그램 실행 → 바로가기 편집·설정 저장 → 최초 펌웨어 적용 → 100%·OK 확인 → 키보드 재시작 → 홈에서 스트림덱 진입.

1. [릴리스](https://github.com/Fung0152/aula-l99-korean-streamdeck/releases/tag/v1.1.0)의 **Windows 포터블 ZIP**을 폴더 전체로 압축 해제합니다. EXE만 옮기지 마세요.
2. USB 모드에서 `L99StreamDeck.exe`를 실행합니다. 연결은 자동으로 켜집니다. 각 행의 이름·실행 경로·아이콘을 설정하고 **설정 저장**을 누릅니다. 웹 주소도 같은 경로 칸에 입력할 수 있습니다.
3. 처음 설치할 때는 **펌웨어 적용**으로 화면 파일을 만듭니다. Fn+스페이스를 약 5초 눌러 화면을 끄고 USB 재연결을 기다린 뒤, 열린 기본 업데이터의 **Start**를 한 번 누릅니다.
4. 약 10분 뒤 **100%·OK**를 확인하면 업데이터를 닫고 키보드를 껐다 켭니다. 그전에는 USB·전원을 유지하세요.
5. PC 프로그램이 연결된 상태에서 키보드 홈의 **스트림덱**으로 들어가 원하는 아이콘을 누릅니다. **뒤로가기**로 해제합니다. 연결을 다시 켰을 때 이미 스트림덱 화면이었다면 홈으로 나갔다가 다시 진입하세요.

| 바꾼 내용 | 사용할 버튼 | 예상 시간 |
|---|---|---|
| 프로그램·파일 경로 또는 웹 주소만 변경 | 설정 저장 | 바로 반영 |
| 키보드에 보이는 이름·아이콘 변경 | 아이콘 적용 | 약 2~3분 |
| 최초 설치·화면 구성 변경·전체 복구 | 펌웨어 적용 | 약 10분 |

**아이콘 적용**도 USB 모드에서 화면을 끈 후 진행하고, 검증 완료 안내 뒤 키보드를 다시 켭니다. 실행 경로만 바꿀 때는 다시 기록하지 않습니다. 별도 통합 화면 ZIP까지 순서대로 모두 기록할 필요는 없습니다.

최소화하면 트레이에서 계속 연결됩니다. Windows 자동 시작은 상단 체크박스로 등록하며, X는 트레이·완전 종료·취소를 묻습니다. 전체 적용은 사용자 사진·GIF·배경을 덮어쓸 수 있으므로 보존할 콘텐츠를 먼저 고려하세요.

파일 선택 예시, 11버튼 배치, 전체·아이콘 적용 절차, 트레이 사용과 오류 대처는 **[자세한 사용 안내](app/USAGE.ko.md)** 및 **[English guide](app/USAGE.en.md)**에 정리했습니다.

## 입력 방식과 제약

홈의 스트림덱 진입은 넘패드 `-`, 뒤로가기는 넘패드 `+` 신호를 사용합니다. 스트림덱 안에서는 왼쪽 위부터 `0~9`, `/` 순서로 11개 버튼을 처리합니다. **NumLock을 켜세요.** 연결 중 `-`/`+`는 예약되며, 스트림덱 모드에서 물리 넘패드 숫자·나누기도 바로가기로 처리됩니다. 뒤로가기로 모드를 끝내면 숫자·나누기는 일반 입력으로 돌아갑니다. 완전 종료하면 예약을 해제합니다.

PC 연결 프로그램이 켜져 있어야 앱 실행이 동작합니다. 화면만으로 Windows 프로그램을 직접 실행하지는 않습니다. 한 대의 L99(키보드 표시 버전 1.29)에서 USB 및 2.4GHz 입력을 확인했습니다. 다른 개정판과 블루투스는 미검증입니다.

## 데이터 보존과 개인정보

개인 IP·날씨 지역·좌표·개인 경로·설정 파일·사용자 아이콘 원본·기기에 저장한 사진/GIF 원본·통신 로그·원본 개발 대화는 포함하지 않습니다. 지역 설정을 사용했던 실시간 날씨·습도 도우미도 포함하지 않습니다. 기본 화면의 실시간 정보 메뉴에 PC/날씨 값을 계속 공급하는 기능은 별도 도우미가 필요합니다.

프로그램의 사용자 설정과 아이콘은 실행 폴더의 `data/`에 저장됩니다. Git에서는 제외합니다. 자동 위치 조회·원격 로그 수집·날씨 API 호출은 하지 않습니다. 사용자가 지정한 웹 주소는 기본 브라우저로 엽니다.

아이콘 적용은 전용 영역만 기록하고 전체 CRC를 검증합니다. **전체 적용은 배포 기준 화면을 다시 기록하므로 기기에 저장한 사용자 사진·GIF·배경을 덮어쓸 수 있습니다.** 업로드한 파일은 기기에서 읽어낸 백업이 아닙니다. 복구용 전체 패키지를 확보하고, 기록 중 USB·전원을 유지하세요. 전송 실패 시 자동으로 반복 기록하지 않습니다.

## 소스 실행과 빌드

Windows Python 3.10 이상에서:

```powershell
python -m pip install -r requirements.txt
python app/main.py
python -m unittest discover -s app -p 'test_*.py'
```

포터블 EXE 생성:

```powershell
python -m pip install -r requirements-build.txt
python build.py
```

`app/assets/private-layout.zip`은 개인 설정 없이 생성한 기본 통합 화면입니다. 프로그램은 내부 파일의 SHA-256을 검증합니다. 처음 생성한 기본 배포 리소스 자체는 기기에 새로 기록해 시험하지 않았으며, 같은 구성·기록 경로가 개발 기기에서 확인되었습니다. 자세한 절차는 [사용 안내](app/USAGE.ko.md)를 참고하세요.

## 출처

한글화 작업에는 중국어 화면을 러시아어로 번역한 선행 프로젝트 [softce/aula-l99-research](https://github.com/softce/aula-l99-research)의 **[러시아어 문서 README.ru.md](https://github.com/softce/aula-l99-research/blob/main/README.ru.md)와 화면 리소스 분석을 참고했습니다.** 한국어 번역과 스트림덱 기능은 이를 참고해 별도로 구현했습니다.

**English:** The Korean localization was developed with reference to the **[Russian documentation (README.ru.md)](https://github.com/softce/aula-l99-research/blob/main/README.ru.md)** and display-resource analysis from [softce/aula-l99-research](https://github.com/softce/aula-l99-research), an earlier project that translated the Chinese interface into Russian. The Korean translation and Stream Deck functionality were implemented separately, informed by that work.

 USB 화면 전송 연구는 [gavindi/Aula_L99_Linux](https://github.com/gavindi/Aula_L99_Linux), 한글·영문 비트맵 글꼴은 [quiple/galmuri](https://github.com/quiple/galmuri)를 참고·사용했습니다.

비공식 개조 프로젝트로 AULA 또는 Elgato와 제휴하지 않습니다. 소스 라이선스와 제조사 리소스·업데이터 및 글꼴의 권리 범위는 [THIRD_PARTY.md](THIRD_PARTY.md)를 참고하세요.


---

## English

### AULA L99 Keyboard — Korean Localization & Stream Deck Mod

**This program was written using GPT SOL 6.1. The GitHub project description and documentation were also written with GPT.** Because the code was developed with GPT, we recommend reviewing the code, file hashes and device connection with GPT when applying the modifications. AI assistance does not guarantee compatibility with every hardware revision.

**Recorded cumulative token usage: 285,153,587 tokens**, as of **2026-11-14 13:58:50 KST**.

| Category | Tokens |
|---|---:|
| Input, including cached input | 284,767,832 |
| Cached portion of input | 282,533,632 |
| Uncached portion of input | 2,234,200 |
| Output | 385,755 |
| **Total: input + output** | **285,153,587** |

This is a snapshot of the local development conversation's cumulative usage. Later work is not included. Cached input is already part of input and must not be added again. The figures include repeatedly supplied context and cache reuse; they do not represent newly written text or monetary cost. Raw conversations, usage logs and personal information are not published.

### v1.1.0 update

- Fix shortcuts being disabled in 2.4 GHz mode merely because the screen USB device is absent. Re-enter Stream Deck from Home after connecting.
- Restore the Stream Deck page and shortcuts after wired USB display sleep. This tested prototype is limited to the normal-mode COM4 screen port; other ports do not support automatic restoration.
- Preserve icon transparency, including Windows shell extraction; enlarge inner icons from 48 to 52 pixels. White pixels baked into an image are retained.
- Show all 11 rows in a fixed-size window without scrolling; use a green progress bar.
- Allow vendor-tool photo/GIF/background changes only after validating every fixed-layout range and the known icon region. Write only the icon reservation and independently verify the predicted whole-device CRC afterward.

**Existing users can use the wireless-input fix by replacing only the PC app.** Fully exit the old app, extract the new ZIP to a separate folder, optionally copy the old `data/` folder, and register startup again from the new location. Use Apply icons in USB mode for icon/name changes; Apply firmware is for the initial installation or full recovery.

**Wireless limits:** 2.4 GHz input was confirmed on the user's hardware; Bluetooth is untested. Without USB, the PC cannot detect display sleep or its return to Home. Re-enter Stream Deck after wake, and use Back or Disconnect before ordinary numpad typing. Wireless input with the USB screen still connected may not be distinguished from a wired session. Device updates require USB.

**The Home-background sharing experiment is excluded.** No experimental background patch, device traces or personal settings are distributed. All 24 automated checks passed. The newly generated factory-default release image has not itself undergone another hardware flash test.

### Overview and features

A Windows editor and integrated display resources for the AULA L99. The Chinese menus are localized into Korean, while English menus remain available. The home screen gains a Stream Deck entry button, a page with 11 customizable shortcuts and a back button. Korean and English labels within the Stream Deck area use a pixel font.

This is the **v1.1.0 experimental release** containing the integrated application and display resources rebuilt with factory defaults. It does not include the previous localization-only package or its development history.

- Launch programs, files, folders, shortcuts and HTTP/HTTPS addresses.
- Customize the names and icons of 11 buttons; extract Windows file icons or select an image.
- **펌웨어 적용 (Apply firmware):** apply Korean localization, Stream Deck mode, font changes and configured icons together using the original manufacturer updater.
- **아이콘 적용 (Apply icons):** write only the reserved 384 KB icon region, with CRC checks before and after the operation.
- Automatically connect when the app starts, resume the connection after applying changes, and continue operating in the system tray.
- Optionally start with Windows sign-in. Closing the window offers tray mode, full exit or cancel.

### Installation and use

**Recommended order:** extract the full Windows ZIP → USB mode and NumLock → run the app → edit and save shortcuts → perform the first full update → wait for 100% / OK → restart the keyboard → enter Stream Deck from Home. See the [detailed English guide](app/USAGE.en.md) for button mappings, icon-only updates, tray behavior and troubleshooting.

1. Download the portable Windows ZIP from Releases and extract the **entire folder**.
2. Run `L99StreamDeck.exe`, edit names, targets and icons, then select **설정 저장 (Save settings)**.
3. For the initial installation or a complete layout change, choose **펌웨어 적용 (Apply firmware)**. Use USB mode, hold Fn+Space for approximately five seconds to turn off the display, then click **Start** in the original updater. A full update takes approximately ten minutes.
4. Wait for **100% / OK**, close the updater and restart the keyboard.
5. For subsequent name/icon changes, use **아이콘 적용 (Apply icons)** with the display turned off in the same way. Including full verification, this takes approximately two to three minutes. Restart the keyboard after the completion message.

Changing only a launch target or web address requires **Save settings**, without rewriting display resources. The full-update path uses the original manufacturer updater 1.31; the experimental fast updater is not included.

Minimizing keeps the connection running in the tray. The X button offers tray mode, full exit and cancel. During a full update, the connection is stopped and resumes when the updater window closes. After an icon update, it resumes following successful verification. Closing the updater alone is not treated as proof of a successful firmware update.

### Input mapping and compatibility

Entering Stream Deck mode emits numpad `-`; the back button emits numpad `+`. The 11 shortcut tiles map to numpad `0–9` and `/`, from left to right and top to bottom. **Enable NumLock.** While connected, numpad `-` and `+` are reserved. In Stream Deck mode, the physical numpad digits and divide key also trigger the assigned shortcuts. Leaving the mode restores ordinary digit/divide input; a full application exit releases the hotkeys.

The PC application must remain running to launch Windows applications. The display does not launch them independently. Development and hardware testing used one L99 reporting version 1.29, with USB and 2.4 GHz input confirmed. Other revisions and Bluetooth are unverified.

### Privacy and data preservation

The release excludes personal IP addresses, weather locations and coordinates, personal paths, local configuration files, standalone custom-icon files, photos/GIFs stored on the device, communication logs and development conversations. The weather/humidity helper that previously used a personal location is also excluded. Continuously supplying PC/weather readings to the existing real-time information screen requires a separate helper.

User settings and icons are saved locally under `data/`, which is ignored by Git. The application does not automatically locate the user, collect remote logs or call a weather API. User-configured web addresses open in the default browser.

Icon updates target only the reserved icon region and verify the complete image CRC. **A full update writes the distribution's reference image and may overwrite photos, GIFs or backgrounds saved on the device.** The distributed image is not a readback backup of a keyboard. Keep a full recovery package available and maintain USB power throughout an update. Failed transfers are not automatically retried.

### Running and building from source

On Windows with Python 3.10 or newer:

```powershell
python -m pip install -r requirements.txt
python app/main.py
python -m unittest discover -s app -p 'test_*.py'
```

To build a portable executable:

```powershell
python -m pip install -r requirements-build.txt
python build.py
```

`app/assets/private-layout.zip` contains the integrated reference image generated without personal settings. The app checks its SHA-256. This freshly rebuilt factory-default distribution image has not itself been flashed for a new hardware test; the corresponding layout and transfer paths were tested on the development device. See [the usage guide](app/USAGE.ko.md) for further details.

### Acknowledgments

The Korean localization references the **[Russian documentation (README.ru.md)](https://github.com/softce/aula-l99-research/blob/main/README.ru.md)** and resource-format analysis of [softce/aula-l99-research](https://github.com/softce/aula-l99-research), which translated the Chinese display interface into Russian. The Korean translation and Stream Deck functionality were implemented separately, informed by this prior research.

USB display-transfer research: [gavindi/Aula_L99_Linux](https://github.com/gavindi/Aula_L99_Linux). Korean/Latin bitmap fonts: [quiple/galmuri](https://github.com/quiple/galmuri).

This is an unofficial modification project, unaffiliated with AULA or Elgato. Source licensing and the separate rights applicable to manufacturer resources, the updater and fonts are documented in [THIRD_PARTY.md](THIRD_PARTY.md).
