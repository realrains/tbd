---
date: 2016-03-02T20:08:11+01:00
title: 버전 제어 시스템 선택
weight: 32
---

## Git and Mercurial

See Git's website{{< ext url="https://git-scm.com" >}} and Mercurial's website{{< ext url="https://www.mercurial-scm.org" >}}

Git과 Mercurial은 수년간 인기 있는 DVCS 기술이었습니다. GitHub 같은 포털들은 특히 Git을 SCM/VCS/소스 제어의 기본 선택지로 만들었습니다. Linux 커널이 Git으로 유지되고 있고 Git의 DVCS의 D-분산 측면을 확실히 활용하고 있지만(많은 분기된 커널 버전들이 오랜 기간 동안 존재할 수 있다는 점에서), 대부분의 기업들은 여전히 단일 리포지터리를 주요한 것으로 간주하고, 그 안에서 단일 브랜치를 장기적인 "가장 가치 있는" 코드 라인으로 간주할 것입니다.

Git 리포지터리에서 Trunk-Based Development를 하는 것은 완전히 가능합니다. 관례상 'main'이 장기적으로 가장 가치 있는 브랜치이며, 로컬 워크스테이션에 클론되면 리포지터리는 'origin'이라는 별명을 얻습니다.

### 포크

Git에서 효과적인 Trunk-Based Development 전략은 개발자가 origin의 포크(그리고 그 안의 'main'의 포크)를 유지하고, Pull-Request가 병합 준비가 된 커밋들이 `origin:main`으로 다시 소비되기 **전에** 코드 리뷰되는 장소가 되는 것에 의존합니다. 다른 브랜칭 모델들도 코드 리뷰를 위해 동일한 Pull-Request 프로세스를 사용합니다 - 이는 GitHub가 이 기능을 출시한 이후 Git으로 작업하는 일반적인 방식입니다.

### 크기 제한

역사적으로, Git과 Mercurial은 압축된 히스토리 크기가 1GB보다 큰 것을 유지하는 데 뛰어나지 않았습니다. 많은 팀들이 그보다 큰 리포지터리 크기를 가지고 있다고 보고했으므로 의견이 다릅니다. 1GB 한계에 빠르게 도달할 수 있는 한 가지 방법은 큰 바이너리 파일들입니다. Git은 압축된 리포지터리에 히스토리를 보관하므로, 자주 변경되는 단일 큰 바이너리라도 전체 사용량을 1GB 이상으로 밀어올릴 수 있습니다.

하지만 올바르게 구성된 Git-LFS 확장을 Git에 사용하면 1GB 제한을 피하거나 수년간 지연시킬 수 있습니다.

git 리포지터리에서 큰 클론 크기를 제한하는 다른 방법들로는 "--shallow-since" 매개변수로 부분 클로닝 날짜 범위를 권장/지정하거나, 예를 들어 GitLab에서 지원되는 git의 더 최근 Partial-Clone{{< ext url="https://git-scm.com/docs/partial-clone" >}} 기능을 사용하여 모든 blob을 가져오지 않고 git 커밋 히스토리만 가져오고, 대신 blob을 필요에 따라/주문형으로 투명하게 다운로드하는 것이 있습니다.

Git은 또한 하나의 클론 가능한 세트 내에서 큰 모듈 연합을 허용하는 Submodules{{< ext url="https://git-scm.com/docs/git-submodule" >}}와 Subtrees{{< ext url="https://blogs.atlassian.com/2013/05/alternatives-to-git-submodule-git-subtree" >}}를 가지고 있습니다. Android 이니셔티브를 위해 Google은 Git-repo{{< ext url="http://source.android.com/source/using-repo.html" >}}도 만들었습니다.



### 루트 레벨 브랜치

왜 이것을 언급하는지는 나중에 명확해질 것이지만, Git과 Mercurial은 체크아웃 클론의 루트 폴더에서부터 브랜치를 유지하고, 브랜치 및/또는 리포지터리에 대한 읽기 및/또는 쓰기에 관해 사용자에 대한 단일 권한을 유지합니다.

### 향후 개발

Mercurial이 Google과 같은 곳이 필요로 하는 바로 그 리포지터리 영역으로 밀어넣을 수 있게 해주는 기여를 받고 있다는 제안이 있습니다.

Git과 Mercurial은 브랜치나 디렉터리 권한을 가지지 않지만, 이들을 번들로 제공하는 일부 플랫폼들은 브랜치 권한을 추가합니다.

### Linus Torvalds가 Google 직원들에게 Git 발표

2007년으로 돌아가서, Linus Torvalds는 Mountain View 사무실에서 Google 직원들에게 Bitkeeper에서 영감을 받은 Git을 발표했습니다:

<div noprint style="position: relative; padding-bottom: 56.25%; padding-top: 30px; height: 0; overflow: hidden;"><iframe src="//www.youtube.com/embed/4XpnKHJAok8" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;" allowfullscreen frameborder="0"></iframe></div>

<!-- print <img src="linus-git.png"> print -->
<!-- print <br/> print -->
<!-- print <a href="https://youtu.be/4XpnKHJAok8">Video Available at https://youtu.be/4XpnKHJAok8</a> print -->

그는 2년 전에 이를 만들기 시작했고, 이제 이것은 #1 VCS 선택지입니다. Google은 이 시점에서 몇 년간 Monorepo 스타일의 Trunk를 후회 없이 운영하고 있었습니다. 일부 Google 직원들은 나중에 개발자 워크스테이션에서 로컬 브랜치의 Git 운영을 허용하도록 Perforce(아래 참조) 설정을 확장했습니다.

### 플랫폼 소프트웨어 선택지

* GitHub {{< ext url="https://github.com" >}} - Git, 클라우드
* GitHub Enterprise {{< ext url="https://enterprise.github.com/home" >}} - GitHub의 온프레미스 에디션의 Git
* GitLab {{< ext url="https://about.gitlab.com" >}} - Git, 클라우드 및 온프레미스 설치
* Atlassian's Bitbucket server {{< ext url="https://www.atlassian.com/software/bitbucket/server" >}} - Git
* RhodeCode {{< ext url="https://rhodecode.com" >}} - Git, Mercurial, Subversion
* Assembla {{< ext url="https://www.assembla.com" >}} - Git, Mercurial, Perforce, Subversion
* Git용 다양한 Collabnet{{< ext url="http://www.collab.net" >}} 제품 및 서비스
* Microsoft's Visual Studio Team Services{{< ext url="https://visualstudio.microsoft.com/team-services" >}} - Git, 클라우드
* Microsoft's Team Foundation Server{{< ext url="https://www.visualstudio.com/tfs" >}} - Microsoft의 온프레미스 에디션의 Git

## Perforce

Perforce's website{{< ext url="https://www.perforce.com" >}}

### 순수 Perforce

Perforce는 폐쇄 소스의 산업용 강도 VCS입니다. Pixar는 영화를 만드는 데 필요한 모든 것을 여기에 저장하고, Adidas는 모든 디자인을 여기에 저장합니다. 2012년까지 Google은 Trunk와 수십 테라바이트의 히스토리를 여기에 보관했습니다. 규모가 커지면서 인하우스 솔루션으로 이전했습니다. Perforce는 'p4d'(단일 서버 측 실행 가능한 바이너리 파일)가 전체 서버이며 설치할 필요가 없이 그냥 실행하면 된다는 점에서 독특합니다.

Perforce는 일반적으로 개발자 워크스테이션에서 읽기 전용 비트를 유지하는 마지막 VCS 기술입니다. 소스 파일이 읽기 전용이라는 사실에 직면하지 않도록 서버와의 네트워크 작업을 처리하기 위해 IDE용 플러그인이 반드시 필요합니다. Perforce(p4) 클라이언트가 소스 파일 편집과 관련하여 읽기 전용 비트 전환을 위해 서버를 관여시켜야 하기 때문에, 서버에 대한 영구 연결이 필요합니다. 이것이 가능하게 하는 것은 클라이언트에서 매우 큰 파일 세트에 대한 작업 속도입니다. Perforce 서버는 'p4 sync' 작업을 수행하기 전에 이미 작업 복사본에서 업데이트해야 할 파일들을 알고 있습니다. 로컬에서 변경된 파일을 찾기 위한 디렉터리 순회의 필요성을 없애고, 동기화 작업을 1-2초로 제한할 수 있음을 의미합니다.

역사적으로 Perforce는 그 안의 파일들의 히스토리를 **로컬에서** 보여줄 수 없었습니다. 히스토리 작업을 위해 다시 서버 연결이 필요했습니다. 하지만 새로운 버전의 Perforce에서 여러 DVCS 기능들(아래 참조)이 이제 로컬 히스토리를 허용합니다.

Perforce는 루트뿐만 아니라 모든 하위 디렉터리에서 브랜치를 설정할 수 있습니다. 또한 큰 소스 트리와 작은 소스 트리 내의 모든 디렉터리(또는 브랜치)에서 읽기 및/또는 쓰기 권한을 지정할 수 있습니다.

#### 코드 리뷰 없음

Perforce는 전통적인 서버 데몬에 코드 리뷰 기능이 통합되어 있지 않습니다. GitSwarm이라고 불리는 수정된 GitLab을 '사이드 설치'로 커스터마이징함으로써, Perforce는 이제 코드 리뷰 기능을 가지게 되었습니다. 또한 단순히 Swarm이라고 불리는 대안적인 사이드 설치(약간 오래된 제품)로도 이를 제공하는데, 이는 GitSwarm의 Git 기능은 제공하지 않지만 코드 리뷰와 같은 팀웨어 기능의 대부분을 추가합니다.

### Git Fusion

Perforce 팀에서 제공하는 VM 어플라이언스가 있는데, 이는 인프라에 설치되어 순수 Perforce 서버와 개발 워크스테이션에서 순수 Git 워크플로를 사용하려는 요구 사이를 중재할 수 있습니다.

Perforce 리포지터리에서 Git Fusion 클론을 사용하고 클라이언트 스펙이 지정되면, 히스토리가 완전한 소스 트리의 부분집합 표현을 얻을 수 있습니다. 이는 깔끔한 기능입니다. Git Fusion을 통해 체크아웃된 것들은 읽기 전용 비트 기능에 의해 제약받지 않습니다.

GitSwarm이 이를 어느 정도 대체합니다.

### p4-git과 p4-dvcs

P4-git은 Git Fusion 기술과 매우 유사하지만 Perforce 팀에서 직접 만든 것은 아닙니다. 또한 (Git Fusion처럼) 두 번째 서버 어플라이언스를 실행할 필요가 없습니다.

2015년에 Perforce 기술들은 커스텀 DVCS 기능을 포함하도록 확장되었습니다. p4-git의 모든 기능을 갖지만 Git 호환성은 없습니다.

Git Fusion과 마찬가지로, p4-git과 p4-dvcs를 통해 체크아웃된 것들은 p4d의 읽기 전용 비트 제어에 의해 제약받지 않습니다.

## Subversion

Subversion's website{{< ext url="https://subversion.apache.org" >}}

Subversion (Svn)은 16년간 개발되어 왔으며 CVS를 대체할 절실히 필요한 오픈소스였습니다. Perforce의 일부 기능들을 추구하지만 상당히 느리게 개발됩니다. 아무도 Subversion을 Perforce 사용 수준까지 밀어올리지 못했지만, 그것이 가능성으로 주장되고 있습니다.

Subversion은 Perforce와 마찬가지로 디렉터리와 브랜치 수준까지 읽기 및 쓰기 권한을 가집니다.

흥미롭게도 "Subversion vs Git" 웹사이트{{< ext url="https://svnvsgit.com/" >}}가 있는데, 이는 Subversion과 Git의 비교에 대한 일부 널리 퍼진 커뮤니티 신념들에 반박을 시도합니다.

또한 Subversion이 새로 생성된 리포지터리에 대해 'trunk', 'tags', 'branches'의 기본 루트 디렉터리를 가지고 있음에도 불구하고, Subversion 팀 자체는 Trunk-Based Development를 하지 않는다는 점도 주목할 가치가 있습니다.

### 코드 리뷰 없음

Subversion은 로컬 브랜칭 기능이 없으며, 코드 리뷰를 위해서는 서드파티 서버를 함께 설치해야 한다는 점을 주목하세요. 또는 더 나은 선택은 아래와 같은 코드 리뷰가 통합된 플랫폼을 사용하는 것입니다.

### Git-Svn

Subversion 백엔드를 처리할 수 있게 해주는 Git 확장이 있습니다. Git-subversion 클론은 Git의 모든 로컬 히스토리, 로컬 브랜칭 가능성을 가집니다. 이 작업 모드에서 제공되는 로컬 브랜칭 가능성은 매우 편리하며, 설치한 어떤 Svn 호스팅 플랫폼과도 쉽게 작동해야 합니다.

주의: Subversion에서의 클론은 Git에서의 동등한 클론보다 수십 배 느릴 수 있습니다. 더 많은 대화가 오가는 전통적인 Subversion 와이어 프로토콜을 사용하여 클라이언트 측에서 압축된 Git 히스토리를 재생성하기 때문입니다. 실제로 적당한 크기의 팀에 대한 수년간의 커밋들의 초기 클론은 몇 시간이 걸릴 수 있습니다. 

### 플랫폼 소프트웨어 선택지

* RhodeCode{{< ext url="https://rhodecode.com" >}} - 온프레미스 설치형
* 다양한 Collabnet{{< ext url="http://www.collab.net" >}} 제품 및 서비스
* ProjectLocker{{< ext url="http://projectlocker.com" >}} - 클라우드
* Deveo{{< ext url="https://deveo.com/svn-hosting" >}} - 클라우드
* RiouxSvn{{< ext url="https://riouxsvn.com" >}} - 클라우드
* SilkSvn{{< ext url="https://sliksvn.com" >}} - 클라우드
* Assembla{{< ext url="https://www.assembla.com/subversion" >}} - 클라우드 및 온프레미스 설치형
* XP-dev{{< ext url="https://xp-dev.com" >}} - 클라우드
* Codeplex{{< ext url="https://www.codeplex.com" >}} - 클라우드

## Team Foundation Server - TFS

TFS's website{{< ext url="https://www.visualstudio.com/tfs" >}}

Microsoft는 2000년대 중반에 **커스텀 VCS 기술** "TFVC"와 함께 TFS를 출시했습니다. 90년대에 그들을 위해 컴파일된 Perforce의 특별 버전인 내부 'SourceDepot' 도구를 가지고 있으며, TFS가 그 기술의 작업 방식 중 일부를 반영한다고 합니다. 이는 다면적인 서버 플랫폼으로 성장했습니다. 아마도 전체 기업의 애플리케이션 라이프사이클 관리 요구사항을 위한 원스톱 쇼핑일 수도 있습니다. 최근 TFS에서 Microsoft는 처음에 개발한 독점 VCS보다는 그 안에서 Git을 사용하도록 권장했습니다.

TFS는 Trunk-Based Development 사용과 완벽하게 호환됩니다.

참고: Microsoft는 Git을 위한 일부 Monorepo 사용을 허용하는 Git Virtual File System으로 Git 커뮤니티에 기여하고 있습니다{{< ext url="https://github.com/Microsoft/VFSForGit" >}}.

## PlasticSCM

Plastic's website{{< ext url="https://www.plasticscm.com" >}}

PlasticSCM은 Git과 Mercurial 같은 현대적인 DVCS이지만 폐쇄 소스입니다. Trunk-Based Development와 호환되며 상당히 자급자족적입니다(통합된 코드 리뷰 등을 가짐). Plastic은 큰 바이너리를 매우 잘 처리하며 브랜치의 진화를 보고, diff를 보고, 병합을 실행하는 등을 위한 직관적인 "Branch Explorer"와 함께 제공됩니다. 개별 리포지터리 크기에 대해서는 수 테라바이트도 드물지 않습니다. 적어도 일부 게임 업계 고객들의 경우 말입니다.

또한 이는 시맨틱 병합을 가진 최초의 현대적 VCS입니다 - 선택된 프로그래밍 언어들과 개발자들이 수행하는 리팩터링을 이해합니다. 예를 들어 50줄 길이의 메서드에 대한 "메서드 이동"은 한 커밋에서 50줄이 추가되고 50줄이 삭제되는 것이 아니라, 훨씬 더 *정확하고* 간결한 diff 표현입니다.

Plastic은 한 개발자가 소스 내에서 메서드를 이동시키고 다른 개발자가 동시에 이전 위치에서 메서드 내용을 변경하는 상황도 침착하게 처리합니다. Plastic은 그것을 전혀 충돌로 간주하지 않고, 그냥 조용히 병합을 수행합니다 - 메서드가 이동되고 새로운 위치에서 변경됩니다.

