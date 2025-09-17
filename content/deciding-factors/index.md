---
date: 2016-02-01T20:08:11+01:00
title: 결정 요인
weight: 21
---

## 릴리스 주기

팀이 릴리스 간격을 늘리도록 압박하는 요인들이 많이 있습니다. 다음과 같은 것들이 있습니다.

### 반복 기간

서로 다른 애자일 팀들은 서로 다른 반복(iteration) 길이에 집중합니다. 어떤 팀은 3주 반복으로 작업하고, 어떤 팀은 2주,
또 어떤 팀은 1주로 작업합니다. 일부 팀은 아예 반복이 없기도 합니다 - 특히 지속적 배포(Continuous Delivery)를 하는 팀들이 그렇습니다.

만약 4주 또는 그 이상의 반복 길이를 사용하고 있고, 그 4주 각각이 릴리스와의 근접성에 따라 달라지며 이를 변경할 수 없다면
곤경에 처할 수 있습니다. 트렁크 기반 개발의 원칙을 따르고 지속적 통합(Continuous Integration) 데몬의 혜택을 받을 수는 있지만
(모든 브랜칭 모델이 그렇듯이), 지속적 배포(Continuous Delivery)나 지속적 배포(Continuous Deployment)까지는 완전히 달성하지 못할 것입니다.

### 워터폴

이것은 간단합니다. 워터폴 방식을 사용하고 있다면, 트렁크 기반 개발에 필요한 "빌드를 깨뜨리지 말라"는 신조와는
전혀 거리가 멉니다. 익스트림 프로그래밍(Extreme Programming)과 같은 짧은 반복의 애자일 방법론을 고려해보세요.

### 스토리 크기

트렁크 기반 개발은 작은 스토리/태스크를 가져야 합니다. 최적의 상황은 변경 작업을 시작해서 완료하고 코드 리뷰를 위해
푸시하기까지 몇 시간밖에 걸리지 않는 것입니다. 며칠보다 길어지면, 여러 개발자들을 트렁크가 아닌 브랜치에 모아놓고
나중에 머지하라는 압박이 생길 것입니다. 더 나쁜 경우에는 개발자들이 진행 중인 브랜치에서 브랜치/포크를 만들게 될 수도 있습니다.
가장 나쁜 경우는 변경이 완료되지 않았음에도 불구하고 브랜치에서 중간 머지를 가져가는 것입니다.

일반적으로 말해서, 전체 개발팀은 스토리/태스크를 더 작은 스토리/태스크로 나누기 위해 할 수 있는 모든 것을 해야 합니다.
애자일에서는 스토리를 분할하는 데 도움이 되는 INVEST 니모닉{{< ext url="https://en.wikipedia.org/wiki/INVEST_(mnemonic)" >}}이 있습니다.

### 빌드 시간

빌드 시간을 짧게 유지하는 것이 중요한 이유는 개발자가 하루에 할 수 있는 커밋 수에 직접적으로 영향을 주기 때문입니다.
빌드 시간이 몇 분 정도라면, 개발자들은 높은 속도를 유지할 가능성이 높습니다. 빌드 시간이 30분 또는 그보다 나쁘다면,
개발자들은 하루에 몇 번의 커밋만 하도록 속도를 조정하고 처리량이 떨어지게 됩니다.

## VCS 기술 선택

VCS/소스 제어 기술 선택은 팀의 트렁크로부터 하루에 여러 번 update/pull/sync를 용이하게 해야 합니다.
이미 모든 것의 최신 버전을 가지고 있는 상황에서 update/pull/sync의 소요 시간은 3초 미만이어야 합니다.
공유 트렁크가 앞서 있는 경우에도 15초를 넘지 않아야 합니다.

구버전의 ClearCase와 PVCS Dimensions는 전자는 30분, 후자는 45분이 걸렸습니다.
두 명의 팀원이 동시에 update/pull/sync 작업을 시도한다면 그 두 배가 걸렸습니다. 이런 구성에서는
팀이 트렁크 기반 개발을 실천하는 것이 완전히 불가능했습니다.

### 레포에 바이너리?

바이너리의 개수와 업데이트 빈도에 따라, 일부 SCM/VCS/소스 제어 기술이 다른 것들보다 더 나을 수 있습니다.
Perforce는 테라바이트의 바이너리와 텍스트 소스를 처리할 수 있습니다. Subversion도 그것을 목표로 합니다. Git은
Git-LFS 모드{{< ext url="https://git-lfs.github.com/" >}}로 구성된 경우에만 큰 바이너리를 처리할 수 있습니다.

### 레포 크기?

Git과 Mercurial은 (Git-LFS를 제외하고) 1GB를 초과하는 히스토리를 가지지 않는 것이 권장됩니다. 그보다
몇 배 더 큰 클론들이 여전히 작동한다는 현장 보고가 있지만, 개발팀은 1GB를 상한선으로 제안합니다. Git을 사용하고
매년 그 상한선을 돌파하려면, 레포지토리를 계속 아카이브하고 더 많은 여유 공간을 갖기 위해 히스토리가 없는 새로운
레포지토리를 시작해야 하는 상황에 처할 수 있습니다. 아카이브는 GitHub에서 레포지토리 이름을 변경하고 모든 히스토리,
이슈, 코드 리뷰 코멘트가 그대로 유지되도록 읽기 전용으로 만드는 것처럼 보일 수 있습니다. 더 간단한 클론 합리화 전략에는
클론할 때 "--shallow-since" 날짜를 권장하거나, 최근의 부분 클론 기능을 활용하여 필요할 때까지 히스토리 블롭을 가져오지 않고
전체 레포 커밋 히스토리를 클론하는 것이 포함될 수 있습니다.


### 최대 커밋 빈도

"순수한" Git에서, 동료가 브랜치에 커밋/푸시를 먼저 했을 때(그들의 코드 리뷰와 자동화된 CI가 통과한 경우) 당신이
푸시하려고 했다면, Git은 먼저 pull을 해야 한다고 알려줄 것입니다. pull을 하고, 머지 충돌을 해결한 후(hopefully none),
다시 푸시합니다. 매우 활발한 레포지토리에서는 같은 문제에 직면하지 않고 이런 식으로 푸시할 수 있을 만큼 충분히 긴 시간 창을
찾는 데 어려움을 겪을 수 있습니다. 이것을 "푸시 경쟁(race to push)"이라고 합니다.

호스팅된 git 서비스의 포크 기반 "pull request"와 유사한 브랜치 기반 "merge request"는 충돌이 발생하지 않는 한
로봇이 pull request 브랜치를 `origin:main`과 자동으로 동기화하여 이 문제를 어느 정도 해결합니다.

GitHub을 레포지토리 호스트로 사용하고 있다면, "푸시 경쟁" 문제를 해결하는 데 도움이 되는 도구가 있습니다.
Bors-NG{{< ext url="https://github.com/bors-ng/bors-ng" >}}라고 불리며, GitHub pull request를 위한 머지 봇입니다.
최신 트렁크 버전을 브랜치에 머지하고, 필요한 모든 테스트를 실행하고, 결과를 다시 트렁크로 머지하는 것을 처리하며,
이를 큐로 관리하여 이런 경쟁 상황을 제거합니다.

그러나 Pull Request가 있더라도, 공유 레포에 대한 매우 높은 커밋 빈도는 경합과 인위적인 직렬화를 의미합니다.
Microsoft는 이것을 그들의 Git Virtual File System (~~GitVFS~~ ~~GVFS~~ VFS for Git{{< ext url="https://github.com/Microsoft/VFSForGit" >}}
현재 Windows 전용)의 동기 중 하나로 인정했습니다.

{{< quote title="Git은 큐가 심하게 막히게 만드는 중요한 직렬화 지점들을 가지고 있다" >}}
<span>&mdash; Brian Harry</span><br>
<span style="margin-left: 30px">Brian의 "More on GVFS" 블로그 항목 참조<span class="rref"><a class="inline-ref" style="border-bottom: 0" target="_blank" href="https://blogs.msdn.microsoft.com/bharry/2017/02/07/more-on-gvfs/"><img style="padding: 0 0 0 3px; width: 16px; height: 14px" src="/images/ext.png" alt=""></a></span></span>
{{< /quote >}}

몇 년 내에 Git도 거대한 규모를 처리할 수 있을 것이라고 확신합니다. Microsoft 기술을 사용하든,
아니면 다른 방법을 사용하든 말입니다.

## 콘웨이의 법칙

조직은 조직 자체의 구조를 반영하는 애플리케이션과 서비스를 만듭니다{{< ext url="https://en.wikipedia.org/wiki/Conway's_law" >}}.
만약 당신의 조직이 이런 식으로 느껴지고, 모노레포(Monorepo)가 적합하지 않다고 느껴진다면, 마이크로서비스가 당신을 위한 방향일 수 있습니다.

## 데이터베이스 마이그레이션

트렁크 기반 개발 방식으로 데이터베이스 스키마를 관리하려면, 테이블 구조 변경을 소스 제어 하에서 처리하는 방법을 찾아야 하고,
심지어 새로운/변경된 컬럼이 발생한 곳에서 기존 데이터를 관리해야 합니다. Pramod Sadalage와 Scott Ambler의 책
"Refactoring Databases: Evolutionary Database Design"{{< ext url="https://www.amazon.com/Refactoring-Databases-Evolutionary-paperback-Addison-Wesley/dp/0321774515" >}}가
그것에 대해 더 자세히 다루고 있으며, [Continuous Delivery](/continuous-delivery/) 책도 마찬가지입니다.

## 공유 코드

트렁크 기반 개발 팀들은 일반적으로 소스 트리의 다른 부분에 대한 기여와 관련하여 공통 코드 소유권 규칙을 가지고 있습니다.
완전히 평등한 시스템을 가지고 있지 않다면, 트리에 대한 기여를 위한 객관적인 규칙을 가지고 있습니다.
표준에 집중하고 우선순위가 정해진 공정한 코드 리뷰를 약속하는 규칙들입니다. 트렁크 기반 개발 팀들은
트렁크 내의 디렉토리에 대해 세분화된 쓰기 권한을 가질 수 있지만, 트렁크의 파일을 읽는 데는 **절대** 어떤 장애물도
두지 않습니다 - 모든 사람이 모든 것을 볼 수 있습니다.

<!-- ## Parallelization

## CI capacity

## QA style

## Environments

### Developer workstations

### Shared services infra

## Code review

## Live config changes

## Tech debt accumulation

## Incident handling

## Backlog management

-->
