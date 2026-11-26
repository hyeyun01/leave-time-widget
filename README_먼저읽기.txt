시나모롤 퇴근 안내 위젯 - GitHub 자동 EXE 빌드

이 패키지는 GitHub의 Windows 빌드 서버를 이용해 EXE를 만드는 구성입니다.
현재 대화 환경에서는 사용자의 GitHub 계정에 로그인하거나 저장소를 만들 수 없으므로,
아래 최초 설정은 사용자가 직접 해 주어야 합니다. 이후에는 Actions에서 EXE를 받을 수 있습니다.

최초 1회 설정
1. https://github.com 에 로그인합니다.
2. 우측 상단 + 버튼 > New repository를 선택합니다.
3. 저장소 이름을 leave-time-widget 으로 입력하고 Public 또는 Private로 생성합니다.
4. 저장소 화면에서 Add file > Upload files를 선택합니다.
5. 이 압축 파일 안의 launch_widget.pyw, mascot.png, .github 폴더를 업로드합니다.
   중요: .github/workflows/build.yml 경로가 그대로 유지되어야 합니다.
6. Commit changes를 누릅니다.
7. 저장소의 Actions 탭 > Build Windows EXE 작업을 선택합니다.
8. 완료된 실행 항목을 열고 Artifacts에서 LeaveTimeWidget-Windows를 다운로드합니다.
9. ZIP 압축을 풀면 LeaveTimeWidget.exe가 있습니다.

빌드가 자동으로 실행되지 않으면 Actions 탭에서 Build Windows EXE > Run workflow를 누릅니다.

주의
- 이 빌드는 GitHub Actions의 Windows 서버에서 실행됩니다.
- EXE는 다운로드한 Windows PC에서 실행합니다. Windows SmartScreen 경고가 나타날 수 있습니다.
- 개인용으로 사용하세요. 배포하거나 이미지를 재배포할 권리는 별도로 확인해야 합니다.
