---
date: 2016-12-01T20:08:11+01:00
title: 게임 체인저
weight: 121
---

80년대 초부터 여러 요소들이 모범 사례를 트렁크 기반 개발로 **밀어내거나** 또는 그로부터 **멀어지게** 했습니다.

이러한 것들을 설명하는 데 사용되는 언어는 시간이 지남에 따라 변화했습니다. 소프트웨어 구성 관리(SCM)는 오늘날 버전 관리 시스템(VCS)보다 덜 사용됩니다. 더 간단한 용어인 "소스 제어"도 최근에 더 자주 사용되는 것 같습니다.

마찬가지로 '트렁크'와 '브랜치'는 공통 조상을 가지고 있고 명백하게 (그리고 반복적으로) 병합 가능한 제어된 코드 라인의 용어로 항상 사용되어온 것은 아닙니다.

## Revision Control System - RCS (1982)

![](to_tbd1.png)

RCS는 Walter F. Tichy가 만든 간단하지만 '초창기' 버전 관리 기술이었습니다.

Tichy의 1985년 논문
"RCS - A System for Version Control"{{< ext url="https://www.gnu.org/software/rcs/tichy-paper.pdf" >}}에서 트렁크 중심 사용 모드는 "가느다란 브랜치"로 설명됩니다. 3.1절 "언제 브랜치가 필요한가?"에서
그는 네 가지 이유로 트렁크에서 벗어난다고 말합니다:

<div style="padding-left: 40px"><span style="font-size: 120%">&ldquo;</span>
젊은 수정 트리는 가느다랗다: 트렁크라고 불리는 하나의 브랜치로만 구성된다.<br>
트리가 나이를 먹으면서 사이드 브랜치가 형성될 수 있다. 브랜치는 다음 4가지 상황에서 필요하다.<br>
임시 수정, 분산 개발과 고객 수정, 병렬 개발, 그리고 충돌하는 업데이트.
</div>

Tichy는 이 중 두 가지는 임시 브랜치이며 가능한 한 빨리 트렁크로 돌아올 것이라고 제안합니다.

표면적으로 RCS는 다중 브랜치 병렬 개발을 허용했지만, 일부 팀들은 매우 조심스러워했고 '가느다란', 즉 트렁크 기반 개발 사용 모드를 고수했습니다.

참고: 시간이 지나면서 모든 버전 관리 시스템이 이러한 브랜치/병합 언어를 채택하게 되었습니다.

## Concurrent Versions System - CVS (1990)

![](to_tbd1.png)

1986년 Dick Grune이 만든 몇 개의 스크립트들이 1990년 CVS{{< ext url="https://en.wikipedia.org/wiki/Concurrent_Versions_System" >}}의 초기 릴리스로 다듬어졌습니다. 오픈 소스 커뮤니티에서 CVS는 몇 년 후 Subversion이 나올 때까지 유일한 선택이었습니다. 젊은 오픈 소스 커뮤니티에서 CVS의 채택은 기업에서도 그 채택을 촉진했습니다. 많은 브랜치 모델이 가능했지만, 병합은 고통스러웠고 트렁크 기반 개발이 현명한 선택이었습니다. 실제로 CVS는 "트렁크" 브랜치 이름을 대중화했습니다. 비록 그것을 강제하지는 않았지만 말입니다. CVS의 결함은 원자적 커밋이 없었고, 중앙집중식 클라이언트/서버 VCS로서 네트워크를 통한 작업이 매우 수다스러웠으며, 체크아웃된 코드 전체에 번거로운 CVS/ 디렉토리가 있었다는 것입니다.

## Microsoft Secrets book (1995)

![](to_tbd3.png)

Microsoft Secrets: How the World's Most Powerful Software Company Creates Technology, Shapes Markets and Manages
People (Michael Cusumano & Richard Selby, 1995){{< ext url="https://www.amazon.com/Microsoft-Secrets-Powerful-Software-Technology/dp/0684855313" >}}

이 책은 14개 언어로 번역되었고 베스트셀러였으며, 몇 년 전 Microsoft 내에서 확고해진 관행들에 대한 내용이었습니다.

*Microsoft Secrets*에는 Source Library Manager(SLM)를 사용한 Microsoft의 개발자별 워크플로우를 다루는 섹션이 있습니다. 이는 단일 브랜치 모델에 관한 것입니다(이 책은 트렁크나 브랜치라는 단어를 사용하지 않습니다). SLM(일명 "slime")은 Microsoft가 소스 제어를 위해 사용한 내부 도구였습니다. SLM을 사용한 *일일* 개발자 워크플로우는 다음과 같았습니다:

1. 체크아웃 (업데이트/풀/동기화 또는 새로 체크아웃)
2. 기능 구현
3. 빌드
4. 기능 테스트
5. 동기화 (업데이트/풀)
6. 병합
7. 빌드
8. 기능 테스트
9. 스모크 테스트
10. 체크인 (커밋/푸시)
11. 공유 메인 브랜치의 HEAD에서 일일 빌드 생성

저자들은 책에서 #10이 항상 매일 하는 일은 아니라고 언급합니다. 그리고 마지막 단계인 #11은 개발자별이 아니라 팀 내 지정된 "빌드마이스터"를 위한 것이며 수동입니다. 이 워크플로우는 처음에 Excel 그룹에서 개척되었고, 그 다음 Word, 그리고 Windows NT에서 사용되었으며, 이러한 작업 방식의 기간은 1989년경부터 인터뷰가 완료되고 책이 출간된 1995년까지였습니다.

이 책은 또한 Test Case Manager(TCM)와 "Microsoft Test"를 간략히 언급합니다. 이들은 개발자들이 자신의 워크스테이션에서 애플리케이션 테스트를 관리하고 기록/편집/재생하는 것을 돕는 도구들이었습니다. SLM을 사용하는 모든 팀이 이것들도 사용했는지는 명확하지 않지만, Excel 팀은 사용했습니다(적어도 전자는 유지했습니다).

이들은 명백히 트렁크 모델에서 작업하는 팀을 지원하는 관행들입니다.

참고:

1. Steve McConnell의 Rapid Development (1996)도 #11 - 일일 빌드 만들기를 강화합니다.

2. 2000년, 전 Microsoft 직원이자 초기 블로거인 Joel Spolsky는 그의 유명한
"The Joel Test"{{< ext url="https://www.joelonsoftware.com/2000/08/09/the-joel-test-12-steps-to-better-code" >}} 포스팅에서 #11의 장점을 극찬했습니다.

## NetScape's Tinderbox (1997)

![](to_tbd1.png)

NetScape(현재 Mozilla)는 그들의 오픈 소스 제품들의 조각들을 함께 컴파일하고 테스트하는 서비스를 가지고 있었습니다. 그 서비스가 Tinderbox였고 1997년 대중에게 공개되었습니다. 그들의 소스 조직은 CVS로 관리되는 트렁크 스타일의 단일 브랜치였으며, 개별 개발자들이 원하거나 필요한 부분만 체크아웃하고 따라갈 수 있게 했습니다. Tinderbox는 전체 트렁크에서 모든 것이 올바른지 확인하는 안전망이었습니다. 이는 2014년 더 이상 확장할 수 없을 때까지 실행되었습니다{{< ext url="http://oduinn.com/blog/2014/06/04/farewell-to-tinderbox/" >}}.

## Perforce and ClearCase (1998)

![](away_from_tbd3.png)

Perforce와 ClearCase는 기업 VCS 시장에 크게 진출했습니다. 두 기술 모두 어떤 브랜치 모델에도 열려 있었고 구현 팀들은 다르게 선택했습니다. 결국, 여러 병렬 활성 브랜치를 실험하려는 사람들의 새로운 의지가 승리했고, 브랜치 이름에 때때로 'trunk'가 포함되었음에도 불구하고 트렁크 기반 개발에 대해 일반적으로 암흑기가 앞에 놓여 있었습니다. Perforce와 ClearCase 모두 괜찮은 병합 추적 기능을 가지고 있었지만, Perforce가 네트워크에서 훨씬 빨랐습니다.

Microsoft는 "Source Depot"이라고 불리는 Perforce의 커스텀 빌드를 설치했습니다. 이것은 SLM/Slime(위에서 언급)을 대체했습니다. 확실하지는 않지만, Microsoft는 당시 Source Depot(SD) 설정 내에서 (트렁크 기반 개발보다는) 여러 활성 브랜치의 가능성을 받아들였을 수 있습니다.

대조적으로, Google은 Perforce를 설치하고(아래 참조) 처음부터 트렁크 기반 개발 모델을 채택했습니다. 그들은 기술과 기법의 실제 발명을 포함하여 그 주변의 추가 도구로 모든 확장 과제에 대응했습니다(아래 참조).

### Perforce's High-Level SCM Best Practices white paper

Laura Wingerd와 Christopher Seiwald는 같은 해 브뤼셀의 SCM 컨퍼런스에서 발표된 이 널리 읽힌 논문{{< ext url="https://www.perforce.com/sites/default/files/pdf/perforce-best-practices.pdf" >}}을 작성했습니다.

이 논문은 'trunk'와 'mainline' 언어를 번갈아 사용하지만, 다음 10년간의 버전 제어 발전의 기초를 마련하는 데 도움이 되는 많은 귀중한 정보들을 담고 있습니다.

## Extreme Programming's Continuous Integration (1999)

![](to_tbd3.png)

Kent Beck{{< ext url="https://en.wikipedia.org/wiki/Kent_Beck" >}}은 1999년 "Extreme Programming Explained"를 출간했습니다. 영향력 있는 XP 방법론의 여러 관행 중에서 Kent가 "위험 감소"라고 느꼈던 "지속적 통합"을 선별해냈습니다.

그는 "시스템을 하루에 여러 번, 작업이 완료될 때마다 통합하고 빌드하라"고 말하며, 개발자 쌍이 적절한 순간에 다가가서 자신들의 코드 기여가 통합 가능하다는 것을 증명하고, 따라서 그 순간 팀원들이 의존할 수 있을 만큼 좋다는 것을 보여주는 예약된 워크스테이션에 대해 자세히 설명합니다. 그 마지막 알림은 종종 그 당시에는 구두로 "빌드 통과, 여러분"이었습니다.

그는 "빠른 통합/빌드/테스트 사이클"의 요구사항을 언급합니다. 이것이 핵심입니다. 실제로, 이 페이지에 나열된 모든 트렁크 기반 개발 지지 게임 체인저들은 (해당 팀의 이전 기법과 비교하여) 일반적으로 더 빠른 빌드에 의해 촉진되었습니다. 그리고 아니, 더 빠르다는 것은 빌드에서 자동화된 테스트 실행을 삭제하거나 주석 처리하는 것을 의미하지 않았습니다. 더 빠르다는 것은 경과 시간을 "몇 분"으로 줄이는 것을 의미했습니다(Kent 다시).

Kent는 1996년 유명한 Chrysler Comprehensive Compensation System(C3) 프로젝트에서 (많은 업계 거물 친구들과 함께) 개척했습니다. C3 프로젝트는 Smalltalk를 언어로 사용했고, OTI의 ENVY가 사용된 버전 제어 도구였습니다. 오늘날의 CR로 구분된 텍스트 파일 시스템들은 각각의 클래스/메서드 히스토리까지 충실도를 가진 세밀한 방향 그래프와 비교하면 둔한 도구라는 점을 주목하는 것이 중요합니다. 그것은 HEAD를 나타내는 교차 태그나 다른 사람의 중요한 세 가지 조합을 가진 다차원 데이터베이스와 더 비슷했습니다. 또한 편재했습니다 - HEAD를 이동하기로 한 결정은 팀원들에게 '업데이트' 작업 없이도 즉시 사용 가능했습니다.

## Continuous Integration paper on MartinFowler.com (2000)

![](to_tbd3.png)

Martin Fowler와 Matt Foemmel{{< ext url="http://blog.foemmel.com" >}}은 2000년 XP의 이 한 부분을 다룬 영향력 있는 기사 "지속적 통합"{{< ext url="https://www.martinfowler.com/articles/originalContinuousIntegration.html" >}}을 작성했습니다. Martin은 2006년에 이를 크게 업데이트했습니다{{< ext url="https://www.martinfowler.com/articles/continuousIntegration.html" >}}.

## ThoughtWorks' Cruise Control (2001)

![](to_tbd3.png)

Martin의 ThoughtWorks 동료들(Alden Almagro{{< ext url="http://aldenalmagro.com/resume.html" >}}, Paul Julius{{< ext url="http://www.pauljulius.com" >}}, Jason Yip{{< ext url="http://jchyip.blogspot.com" >}})은 2001년 초부터 당시 지배적이었던 "Cruise Control"{{< ext url="http://cruisecontrol.sourceforge.net" >}}을 구축해 나갔습니다(CVS, StarTeam용). 이것은 획기적인 기술이었고 체크인을 완전히 검증하는 머신을 원하는 회사들에게 매우 접근 가능했습니다. ThoughtWorks는 이미 전년도에 클라이언트 프로젝트에서 동일한 서버 디자인으로 성공을 거두었고, CruiseControl은 오픈 소스로 만들기 위해 처음부터 다시 작성한 것이었습니다. CruiseControl은 기업에서 꽤 성공적이었고 팀들이 위의 지속적 통합 논문을 읽은 후 쉬운 결정이었습니다.

CruiseControl을 포함한 초기 CI 서버들은 의도된 커밋의 모든 마지막 요소를 받았는지 확인하기 위해 "조용한 기간"을 가지곤 했습니다. 이를 용이하게 하기 위해, 한 번에 한 쌍의 개발자만 체크인이 허용되었습니다. CVS에서 팀의 다른 개발자들은 CruiseControl이 초록불을 켜줬을 때만 "cvs up"을 할 수 있었고, 이는 위의 "빌드 통과, 여러분" 구두 알림을 자동화한 것이었습니다. CruiseControl에서 주목할 만한 특별한 비기능적 특징은 '파이프라인' 설정을 소스 제어에 저장했다는 것입니다. 실제로, 그것은 프로젝트의 소스와 빌드 파일과 함께 있었습니다 - 개발자들이 커밋에서 CI 설정을 조정할 수 있었습니다.

## Apache's Gump

![](to_tbd1.png)

Apache's Gump was built on a similar timeline to CruiseControl but focused more on the binary integration hell of
interdependent Apache (and other) open-source projects. It gave an early warning of integration clashes that were
already or were about to be problematic, for teams. While impressive, it did not gain traction in the enterprise.
This is because enterprises were able to be more buffered from open-source library hell (and the implicit diamond
dependency problem), by limiting the rate at which they upgraded their third-party binary dependencies.

Gump creator, Sam Ruby remembers:

<div style="padding-left: 40px; padding-right: 45px"><span style="font-size: 120%">&ldquo;</span>
The original motivation for Gump wasn't so much continuous<br>
as it was integration - in particular, integration in the large.<br>
Many projects had unit tests but would routinely make changes<br>
that would break their 'contract' and nobody would notice until<br>
well after the changes were released.
</div>

## Subversion's "lightweight" branching (2000 through 2001)

![](away_from_tbd1.png)

Karl Fogel helped start Subversion and remembers one early goal was "CVS + atomicity". **The lack of atomicity in CVS
meant that teams had to coordinate as to who was checking in at any one time** and whether they would avoid
accidentally breaking the build as a result. Early CI servers (as mentioned) used to have a "quiet period"
to make sure they had received every last element of an
intended commit, and that was no longer needed for Subversion and its atomic commits.

In comparison to the clunky CVS, Subversion had "lightweight" branching. This made it easier to consider multiple
branches active in parallel and merge the team's changes back later.

Until v1.5 in June 2008, Subversion had an inadequate "merge tracking" capability, eliminating a class of problems
inherent in branching and merging. The internal mechanism of noting the merge tracking was controversial though, and
Subversion still has edge-case merge bugs today. Like this one{{< ext url="https://issues.apache.org/jira/browse/SVN-4635" >}}.

Subversion by default setup a branch called trunk. That said, it allows any branching model to be used.

## Git's "lightweight" branching (2005)

![](away_from_tbd3.png)

In comparison to the clunky Subversion, Git had "lightweight" branching.
This made it easier to consider multiple branches as active (in parallel) and merged back later. Git's merge engine
was very good too, and had merge tracking from the start. It was more able than prior merge technologies to
silently process complexity.

A critical part of Git was local branching. A developer could make multiple local branches, and even map them to the
same remote branch. Say one could be a feature, part complete and another a surprise bug fix to go back first. Or the
developer could be making alternate implementations of the same complicated thing, to decide later which to push back.
Git does not need a centralized server repo, but enterprise teams are going to have one anyway.

Lastly, Git came with a capability to rewrite history. Although this was a general feature, it is where the history
around your local HEAD is rewritten before you push it back to the shared repository, that is of interest. Say your
Agile story was four tasks and there for four local commits, you can effectively squash those into one commit
before you push it back to the shared repository. There are pros and cons to that, but having the choice is cool.

Generally, Git made it much easier to consider multiple branches as a viable team setup.

## Google's internal DevOps (2006 onwards)

Google's DevOps quest started in 1998, but was only really shared externally from 2006 onwards.

![](to_tbd3_but_secret.png)

Note: Google were practicing Trunk-Based Development since the beginning - Craig Silverstein (the first hire) remembers
setting it up that way. Much of these were secret to Google until much later, including their recommendations for a
70:20:10 ratio for small:medium:large tests, where 'small' were sub-1ms unit tests (no threading, no I/O), 'medium'
were unit tests that didn't qualify for *small* (and probably did TCP/IP headlessly to something), with 'large' being
slower more costly Selenium functional tests. Pyramid like, and in the early to mid-2000's.

### Home-grown CI and tooling

This was 2002 onwards, but only barely documented outside Google, thus the influence is much smaller.

Google is the most famous example of using Scaled CI infrastructure to keep up with commits (one every 30 seconds on
average) to a single shared trunk. Google's setup would also allow the same infrastructure to verify *proposed* commits.

Their VCS technology, at the outset, was Perforce, and it did not have an ability
to effectively do CI on commits that had not yet landed in the trunk. So Google made their own tooling for this and
pending commits were plucked from developer workstations for verification (and code review - see "Mondrian" below).
After its initial creation, Google's now "Google3" setup, gained a UI, Mondrian (see below)
which made the results of the pre-commit CI verification very clear.

### Mondrian (2006)

![](to_tbd3.png)

Tools for code-reviewers/approvers of proposed contributions to trunk were developed internally at Google in the early
2000's as a command-line tool and part of "Google 3". Things would not land in the shared trunk until everyone agreed.
Their culture was that such that reviews were speedy. Getting pending commits to the point of rejection or acceptance
("Looks Good To Me": LGTM) was almost competitive. Some new Googlers (Nooglers) would pride themselves about taking
on random code-review chores and being one of a few people that weigh into the decision moment.

The code review technology marshaled changes for proposed commits to the trunk and stored them outside the VCS in
question (in a database probably). To do that the tech would reach into the developer machine at the appropriate
moment and make a tar.gz of the changes and the meta-data around them, and pull that back to the central system
for global presentation. Anyone could review anything. A review was just on a commit (not a batch of commits). Therefore
code review was continuous.

Reviewers could quickly bring the
marshaled change down to their workstation to play with it, or use it as a basis for a counter proposal. They could put
that back in review again.

In 2006, Guido van Rossum presented one of his bigger contributions - "Mondrian" -
to Googlers. Here is that 'tech talk' on YouTube:

<div noprint style="position: relative; padding-bottom: 56.25%; padding-top: 30px; height: 0; overflow: hidden;"><iframe src="https://www.youtube.com/embed/sMql3Di4Kgc" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;" allowfullscreen="" frameborder="0"></iframe></div>

<!-- print <img src="mondrian.png"> print -->
<!-- print <br/> print -->
<!-- print <a href="https://youtu.be/sMql3Di4Kgc">Video Available at https://youtu.be/sMql3Di4Kgc</a> print -->


Note at the start he says XP practice
"Pair-Programming" is best, and that code review helps fill the gap for situations where you cannot do it.

See Rietveld and Gerrit further on, for continuations of the Mondrian story.


### Selenium Farm (2006)

![](to_tbd2.png)

Google CI infrastructure was expanded to have **a second tier of elastic infrastructure**, for scaled Selenium/WebDriver
testing.

This "Selenium Farm" (internal cloud) was also available to developers at their desks, who just wanted to run such tests against a stood-up
version of what they were working on. Teams who had to run Firefox (etc) on their own desktop on a Friday, were able
to lease one or more Firefox browsers  in parallel on a Monday, and no longer lock up their developer workstations.

Other companies since have been able to deploy their own Selenium-Grid internally or
leverage one of the online services for elastic Selenium testing.

## Branch by Abstraction technique (2007)

![](to_tbd3.png)

Paul Hammant blogged about a 2005 ThoughtWorks client engagement in a Bank of America software development team,
that used the Branch by Abstraction technique{{< ext url="http://paulhammant.com/blog/branch_by_abstraction.html" >}}.
Whereas many had previously used this technique to avoid longer version-control branches in a trunk model, this was the
first time it had been detailed online and given a name (by Stacy Curl).

## GitHub's entire initial platform (2008)

![](away_from_tbd2.png)

GitHub was launched as a portal on February 8, 2008, and features have been added steadily ever since. The initial
version contained forks, which was a formal way of expressing the directionality of related DVCS repositories, and
promoting a forgiveness model for unsolicited changes to source code (as opposed to the permission model that preceded it
for other portals).

### Pull Requests (2008)

GitHub added "Pull-Requests" (PRs) on Feb 23rd, 2008{{< ext url="https://github.com/blog/3-oh-yeah-there-s-pull-requests-now" >}},
while in beta, and popularized the entire practice for the industry when they came out of beta in April of that year.
For source/repo platforms, and VCSs generally, this and "forking generally" was a total game changer, and commercial
prospects of other companies were decided based on their ability to react to this culture change.

#### Code Review built in

Pull Requests came with an ability to leave code review comments for the contribution. That meant that "upstream"
receivers of contributions could parry them with feedback, rather than consume them and fix them which was common
previously.

#### No more clunky patch sets

GitHub's PR system used real branches in Git, and the forks aspect took advantage of the 'D' distributed in DVCS
(albeit distributed to somewhere else in GitHub's server-side directory structure).

The open-source community for one could now step away from patch-sets that were donated by email (or other rudimentary mechanisms).
This forced the entire VCS industry to take note, and plan equivalents, or commit to withering in terms of market
share. It greatly facilitated multi-branch development for teams of course, including (sadly) multiple long-lived
branches.

Pull-Requests changed the dynamics of open source. Now, the original creator of open source was forced to keep up
with PRs because if they did not, one fork with more activity and forward momentum, might steal the community. Perhaps
rightfully so.

#### Timing

In terms of timing GitHub's PR-centric code review was available for open-source use a couple of months before
Google's Rietveld was released, but a 18 months or so after Mondrian was presented in a tech talk that was put out on 
video.google.com.  A few years later Google turned off video.google.com and moved the Mondrian tech-talk video to Youtube 
with its 2006 heritage being a mere note in the "Published on Aug 22, 2012" posting.

### Rietveld code Review (2008)

After Mondrian and while at Google, Guido released Rietveld{{< ext url="https://github.com/rietveld-codereview/rietveld" >}}
in its image (May, 2008) and a fork of that the Gerrit{{< ext url="https://www.gerritcodereview.com" >}} (Oct, 2008) gained a lot of
interest. Facebookers went on to make a similar Phabricator{{< ext url="https://en.wikipedia.org/wiki/Phabricator" >}}
and released that as open source too (Oct, 2010).

## Continuous Delivery Book (2010)

![](to_tbd2.png)

See [Publications - Continuous Delivery](/publications/index.html#continuous-delivery-july-27-2010)

Jez Humble{{< ext url="https://continuousdelivery.com" >}} and Dave
Farley{{< ext url="http://www.continuous-delivery.co.uk" >}} wrote this influential book after a
ThoughtWorks project in London that finished in 2007.
The client was AOL - enough time has passed to share that. Specific DevOps advances were
being made across the industry, but a critical aspect of this mission was that the prescribed go-live date was tight, given the known
amount of work to be completed before then. Tight enough to want to compress the classic 'coding slows down, and
exhaustive user acceptance testing starts' phase of a project. The team had to pull the trigger on plenty of
automated steps, to allow faster feedback loops. This allowed then to have a high confidence in the quality of commits, from only
minutes before. CI pipelines and delta-scripts for database table-shape migrations, in particular, were focused on.

The 2010 'Continuous Delivery' book is the bestselling result. It has been translated into three languages since, and
both authors now have careers that further deliver/describe the benefits for clients. The book ties the foundational
aspects of DevOps, Continuous Integration pipelines, and tight lean-inspired feedback loops together to get a broad
and deep definition of how we should develop software collectively in 2010 and onwards.

Anecdotally the pipelines thinking captures a linear representation of Mike Cohn's famous "Test Pyramid" from his 2009 book,
"Succeeding with Agile"{{< ext url="https://www.amazon.com/gp/product/0321579364" >}}. See Mike's blog entry a month
later too{{< ext url="https://www.mountaingoatsoftware.com/blog/the-forgotten-layer-of-the-test-automation-pyramid" >}},
as well as Martin's recap in 2012{{< ext url="https://martinfowler.com/bliki/TestPyramid.html" >}}.

Dan North{{< ext url="https://dannorth.net" >}} (Mr. BDD), Chris Read{{< ext url="https://www.linkedin.com/in/devopscread" >}}
(an unsung DevOps pioneer) and Sam Newman{{< ext url="http://samnewman.io" >}} were also key in the AOL advances.
Dan North gave a deeper account of the mission at GOTO in 2014{{< ext url="https://speakerdeck.com/tastapod/the-birth-of-devops" >}}
(no video sadly) and was interviewed later by InfoQ{{< ext url="https://www.infoq.com/news/2014/07/birth-cd-devops" >}}.

A year or so before that mission, Sam and Dave were on a different client, UK retailer 'Dixons'. They were part of a team rolling out  
emergent DevOps practices, which they would get to reuse and refine on the following AOL mission. Standouts were:

1. making the test environments have consistent behavior with production environments (very close by not quite 'Infrastructure as Code')
2. QA automation technologies setup by the dev team
3. inducting/co-locating individual QAs with the dev team
4. Test Driven Development (TDD)
5. Acceptance Test Driven development (ATDD)
6. a CI pipeline that included performance tests
7. a focus of team dynamics for high throughput

## Travis-CI's GitHub integration and pass/fail badges (2011)

![](to_tbd1.png)

In 2011, Travis-CI{{< ext url="https://travis-ci.com/" >}} provided easy integrations into GitHub's platform run CI
builds for Pull Requests and the general state of HEAD on any branch. This was visually indicated with "build passes" and
"build fails" badges were inserted into the GitHub UI{{< ext url="https://docs.travis-ci.com/user/status-images/" >}}.
This made it was clear whether the proposed PR would break the build or not were it to be merged into trunk.

## Microservices (2011 and 2012)

The emergence of micro-services as small buildable/deployable things that are glued together with TCP/IP (and
XML/YAML/DNS configuration) reinforced "many small repositories" (they kind of reinforce each other really), while this can be
done with any branching model, the non-trunk models probably had the mindshare. Monorepos were out completely. A
possibility from monorepos teams sharing code and source level a HEAD revision, positively laughed it. The history
page of Wikipedia lists multiple people concurrently pushing the same emergent micro-service
idea{{< ext url="https://en.wikipedia.org/wiki/Microservices#History" >}}.

## Case Study: A Practical Approach To Large-Scale Agile Development (2012)

![](to_tbd1.png)

Gary Gruver, Mike Young, and Pat Fulghum wrote
"A Practical Approach To Large-Scale Agile Development"{{< ext url="https://www.amazon.com/dp/0321821726" >}}
to describe the multi-year
 transformation programme in the HP LaserJet Firmware division. In 2008, there were over 400 engineers dotted around
 the world working on over 10 million lines of printer firmware code in the HP LaserJet Firmware division. There
 were 10+ long-lived release feature branches (one for each product variant), with 1 week required for a build and
 6 weeks required for manual regression testing. The engineers spent 25% of their time working on product support i.e.
 merging features between branches and only 5% of their time on new features.

 For the next couple of years, HP committed to a huge investment in Trunk-Based Development and
 Continuous Integration. All product variants were re-architected as a single product on a Git super-repo, per-variant
 features extracted into XML config files, all engineers worldwide were given the same virtual machine for development,
 and a huge multi-tier continuous build process was fully automated in-house. The results were outstanding, with build
 time reduced to 1 hour and manual testing replaced with a 24 hour fully automated test suite including printing
 test pages. 10-15 builds could be produced a day, engineers spent 5% of their time not 25% on product support and 40%
 of their time not 5% of their time on new features. That is an 8x increase in productivity for 400 engineers.

## TravisCI's per-commit speculative mergeability analysis (2012)

![](to_tbd1.png)

TravisCI was the first{{< ext url="https://blog.travis-ci.com/announcing-pull-request-support" >}} CI service to 
automatically predict a GitHub pull-request's mergeability AND build success/failure 
as if they had landed in main/trunk. Specifically:

1. a speculative merge back to the main/trunk/mainline - only into working-copy as it is for analysis only
2. all the classic compile/unit-test/integration-test/functional-test steps of the regular build, in situ

The speculative merge is discarded every time after #1 (if it can't merge) or #2 (regardless) -
the actual merge result is never pushed off the build server to the remote (in Git terms). It is only the "is this
buildable and mergeable or not" notification that was desired from the exercise.

This feature of TravisCI is for [short-lived feature branches](/short-lived-feature-branches/), 
it is clear now that teams should do
this CI setup **regardless of their branching model**. Yes, even the long-lived branching models also benefit from this,
though they'll be challenged to stay 'green' the whole time, and remain eminently and automatically mergeable back to
the mainline/main.

A few months later, Team City implemented the same feature - {{< ext url="http://tech.labs.oliverwyman.com/blog/2013/01/13/continuous-integration-for-github-pull-requests-with-teamcity/" >}}, 
and a year later Snap-CI also did{{< ext url="https://blog.snap-ci.com/blog/2013/11/07/automatic-branch-tracking-and-integration/" >}} 

What is a reality
in 2017 is that the high bar is every commit, **every branch**, with that speculative merge, and elastically scaled so
that the notification is within seconds of pushing the commit to the shared VCS. Back in 2001 (CruiseControl) we were batching
commits, we would wait a little while to allow checkins to finish (particularly for the non-atomic CVS), and humans would
have to pick apart who actually broke the build.

Surely teams not doing Trunk-Based Development would turn on this speculative merge and build capability for every branch and soon after plan their migration to Trunk-Based Development.

## PlasticSCM's semantic merge (2013)

![](away_from_tbd1.png)

Plastic's semantic diff and merge{{< ext url="http://semanticmerge.com/" >}} capability was launched in March
2013{{< ext url="https://www.infoq.com/news/2013/04/Semantic-Merge" >}}. It allowed a greatly reduced diff for
refactoring commits.

If merges between branches are required, and larger
code changes (like refactorings) are desired, then multi-branch development is a little easier with this. However, Trunk Based
Development's commits are more elegant too, because of it, and in the fullness of time, it might make
on techniques like Branch by Abstraction easier, or reduce the need for it, if merge conflicts happen less often
(according to source-control) for something in 2012 that would have been a definite clash.

Other source-control tools are not doing semantic diff/merge yet (2017), but they should be. Semantic merge is
just as useful for Trunk-Based Development and multi-branch models. It means that there are less likely to be clash
situations for commits a developer wants to do. Maybe that last vision is not quite complete yet, but there's a direction
 to go in now.

## Google revealing their Monorepo Trunk (2016)

![](to_tbd3.png)

In none other than the Association for Computing Machinery's magazine, Googlers Rachel Potvin and Josh Levenberg share
how Google arranges for 95% (25,000) of its software developers to share one trunk in "Why Google Stores Billions of
Lines of Code in a Single Repository"{{< ext url="http://cacm.acm.org/magazines/2016/7/204032-why-google-stores-billions-of-lines-of-code-in-a-single-repository/fulltext" >}}.
They use a [Monorepo](/monorepos/) variant of a trunk, with internal code shared at **source level**, for high-throughput,
low-defect delivery of multiple applications and services. Each application/service has a release cadence chosen by the dev+biz
team in question. Yes, everything works just fine.

A couple of months later, Rachel Potvin presented at the @Scale Conference on the same topic{{< ext url="https://youtu.be/W71BTkUbdqE" >}} - "Why Google Stores Billions of Lines of Code in a
Single Repository":

<div noprint style="position: relative; padding-bottom: 56.25%; padding-top: 30px; height: 0; overflow: hidden;"><iframe src="https://www.youtube.com/embed/W71BTkUbdqE" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;" allowfullscreen="" frameborder="0"></iframe></div>

<!-- print <img src="google-tbd.png"> print -->
<!-- print <br/> print -->

## Microsoft's Git Virtual File System (2017)

![](to_tbd1.png)

Microsoft released ~~GitVFS~~ GVFS in early 2017 on GitHub{{< ext url="https://github.com/Microsoft/GVFS" >}}.

This new technology deserves time and analysis before the full impact is determined. There is a suggestion from Brian Harry's
blog{{< ext url="https://blogs.msdn.microsoft.com/bharry/2017/02/07/more-on-gvfs" >}} that branch reduction was one of
the motivators.

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">13 Nov 2013, Talk</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.youtube.com/watch?v=2QGYEwghRSM">A Practical Approach to Large Scale Agile Development</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">14 Jan 2015, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://dizzythinks.net/from-212-days-to-212-seconds-the-birth-of-devops.html">From 2½ Days to 2½ Seconds - the Birth of DevOps</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">23 Apr 2015, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2015/04/23/the-origins-of-trunk-based-development/">The origins of Trunk-Based Development</a></td>
        </tr>
    </table>
</div>
