# PixelBanana · Windows용 Codex 설치와 첫 실행

[원본 커밋](https://github.com/pkid9212/pixelbanana-skills/tree/ee772464eb9613e5959b90319d8e694ddd91b6a6)에 Codex용 애니메이션 지침 2개와 설치 옵션을 추가한 실험판이다. 오프라인 예제로 처리 과정을 확인했다. 실제 Windows Chrome과 Gemini 생성은 테스트하지 않았다.

## 1. 프로젝트 안에 설치

압축을 풀고 이 파일이 있는 폴더에서 PowerShell을 연다. Python 3.11 이상이 필요하다. 처음에는 프로젝트 안에서만 사용하도록 다음 명령을 실행한다.

```powershell
python -m pip install -r .\pixelbanana\lab\requirements.txt
python .\codex\install.py --all --dest .\.agents\skills
```

영상 추출은 FFmpeg가 필요하다. 이미 PATH에 있으면 추가 설치를 건너뛴다. 없다면 다음 명령으로 Python 패키지를 설치할 수 있다.

```powershell
python -m pip install imageio-ffmpeg
```

다른 프로젝트에서도 쓰려면 위 설치 명령에서 --dest와 그 경로를 빼면 된다. 기본 설치 위치는 사용자 홈의 .agents/skills다. 기존 동명 스킬을 수정했다면 먼저 백업한다. 재설치 시 배포 파일은 덮어쓰고 lab/Test 결과물은 유지한다.

## 2. Chrome 준비

ChatGPT 데스크톱의 Computer Use에서 Chrome을 연결하고 ChatGPT 확장의 파일 URL 접근을 허용한다. 해당 Chrome에서 Gemini에 로그인한다. Codex가 로컬 Python과 같은 PC의 Chrome을 모두 사용할 수 있어야 한다. 이 폴더를 Codex에서 열고 새 세션을 시작한다. 설치 대상은 .agents/skills 아래의 Codex 버전이다.

## 3. 한 번에 한 가지씩 확인

- 정적 PNG · `$pixelbanana 32 wandering merchant`
- 이미지 기반 · `$pixelbanana-anim hero.png로 키 32픽셀의 8방향 대기와 걷기 시트를 만들어 줘`
- 공격 · `$pixelbanana-anim hero.png로 오른쪽을 향하는 공격 4프레임을 만들어 줘`
- 영상 기반 · `$pixelbanana-video-anim hero.png를 사용해 대기 4초와 걷기 4초를 만들어 줘`

hero.png는 작업 폴더에 둔 본인 이미지로 교체한다. 영상 방식은 투명 배경의 원본 크기 픽셀 PNG와 Gemini 동영상 생성 권한이 필요하다. 외부 업로드가 허용된 이미지만 사용한다. 생성은 계정 한도를 사용한다. 자동 첨부가 막히면 출력된 캔버스와 프롬프트로 직접 생성한 뒤 다운로드한 파일의 절대 경로를 전달해 이어갈 수 있다.

## 4. 결과 확인

각 설치 폴더 아래 lab/Test/out을 확인한다. 이미지 방식은 eight 또는 anim, 영상 방식은 vanim이다. 8방향 이미지 방식의 북서·서·남서는 좌우 반전이므로 무기를 든 손을 확인한다. 프레임 아래쪽 발 위치, 얼굴 변화, 방향별 흔들림도 점검한다. 같은 이름으로 재실행할 때 기존 프레임이 교체되므로 새 실험에는 새 이름을 쓴다.
