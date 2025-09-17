---
date: 2016-10-01T20:08:11+01:00
title: 대안 브랜치 모델
weight: 101
---

{{< quote title="Branch: only when necessary, on incompatible policy, late, and instead of freeze" >}}
<span>&mdash; Laura Wingerd & Christopher Seiwald</span><br>
<span style="margin-left: 30px">(1998's High-Level SCM Best Practices white paper from Perforce)</span>
{{< /quote >}}

## 현대의 고처리량 브랜치 모델

### GitHub flow

이는 PR 중심의 트렁크 기반 개발에 매우 가깝습니다. 왜냐하면 개발자 개인이 동시에 여러 개의 (단기적인) 브랜치(또는 포크)에서 활동하는 브랜치 모델이기 때문입니다. 또는 개인보다는 개발자 쌍이 작업하기도 합니다.

중요한 차이점은 릴리스가 **어디서** 수행되는가입니다.

GitHub flow는 메인(트렁크)에 병합하기 전에 브랜치에서 릴리스하는 단계를 보여줍니다:

![](githubflow1.png)
([key](/key/))

이 방식의 한 가지 문제는 다음 릴리스에서 회귀(regression)가 발생할 작은 위험이 있다는 것입니다. 릴리스는 나갔지만 브랜치가 다시 병합되지 않는 경우가 그렇습니다. 또 다른 문제는 이전 릴리스의 일부였던 트렁크의 항목들이 포함되지 않을 수 있어서 (실제로 회귀를 야기할 수 있다는 것입니다).

GitHub 문서가 보여주듯이, 리뷰 댓글은 프로세스의 일부입니다. 위의 타임라인에서 말풍선으로 표시되고 그 뒤에 또 다른 커밋이 이어지는데, 이는 리뷰 피드백을 반영한 것으로 보입니다.

트렁크 기반 개발이 GitHub Flow 모델을 수정하는 방법:

![](../5-min-overview/trunk_pr.png)
([key](/key/))

상황이 정리되고 [단기 기능 브랜치](/short-lived-feature-branches/)가 삭제된 후, 커밋들은 더 큰 하나로 뭉쳐지지 않습니다(Subversion과 Perforce의 경우처럼). 대신 커밋 히스토리의 각각의 적절한 위치로 들어가게 되는데, 이는 여기서 제시한 것만큼 선형적이지 않습니다:

![](githubflow3.png)
([key](/key/))

물론 일련의 커밋을 rebase/squash하면 트렁크에 단일 커밋으로 들어갈 수 있습니다. 또한 브랜치가 삭제된 후에도 리뷰 의견이 여전히 사용 가능하다는 점을 주목하세요. 그래야 하는 것이 맞습니다.

자세한 내용은 GitHub Flow 랜딩 페이지를 참조하세요{{< ext url="https://guides.github.com/introduction/flow/" >}}

### GitFlow 및 유사한 모델

Git Flow는 트렁크 기반 개발과 호환되지 않습니다.

현대에는 이 모델을 맹신하고, 단점이 거의 없이 확장할 여지가 충분하다고 느끼는 사람들이 많이 있습니다. 이는 개발자 **그룹**이 동시에 여러 브랜치(또는 포크)에서 활동하는 브랜치 모델입니다.

![](gitflow.png)
([key](/key/))

- 다이어그램은 Vincent Driessen의 2010년 GitFlow 기사 "A successful Git branching model"에서 복사함{{< ext url="http://nvie.com/posts/a-successful-git-branching-model" >}}

이 브랜치 모델로는 [연속적 릴리스의 동시 개발](/concurrent-development-of-consecutive-releases/)이나 [기능 플래그](/feature-flags/)와 [추상화에 의한 브랜치](/branch-by-abstraction/)가 가능하게 하는 헤징(hedging)을 할 수 없을 것 같습니다.

## 레거시 브랜치 모델

## 여러 개의 트렁크

이는 괜찮아 보이지만 많은 함정이 있습니다. 이 모델을 **하지 않는** 것을 고려해보세요.

일부는 많은 트렁크(그리고 많은 브랜치 - 릴리스용이든 아니든)를 가진 단일 저장소를 사용합니다. 이는 크기(히스토리 포함)에 상한이 없는 VCS 선택에서는 드물지 않습니다. 적어도 이러한 많은 트렁크에 걸쳐 원자적 커밋을 허용하고 있는데, 이는 대규모 리팩토링이 있을 때 발생할 수 있으며, 원자적 커밋은 항상 바람직합니다.

```
root/    
  module_one/
    branches/
      rel_1.0.0/
      rel_1.1.0/          
    trunk/      
      build_file.xml
      src/
        # prod source directory tree
        # test source directory tree
  module_two/
    branches/
      rel_1.0.0/
      rel_1.1.0/          
    trunk/      
      build_file.xml
      src/
        # prod source directory tree
        # test source directory tree
  module_three/
    branches/
      rel_1.0.0/
      rel_1.1.0/          
    trunk/      
      build_file.xml
      src/
        # prod source directory tree
        # test source directory tree
```

저장소의 모든 별도 트렁크에 대해 동기화된 릴리스(같은 주기)가 있고, 그 모든 것에 대해 '릴리스를 위한 브랜치'를 만들고 있다면 많은 트렁크는 바람직하지 않게 됩니다. 루트에서 더 큰 것을 빌드하기 어렵게 만들었습니다. 세 개의 모듈을 가진 하나의 트렁크와 재귀적 빌드 시스템, 또는 Buck이나 Bazel 같은 현대적인 방향 그래프 빌드 시스템 중 하나가 더 좋을 것입니다:

```
root/    
  branches/
    rel_1.0.0/
    rel_1.1.0/          
  trunk/      
    module_one/
      build_file.xml
      src/
        # prod source directory tree
        # test source directory tree
      module_two/
        build_file.xml
        src/
          # prod source directory tree
          # test source directory tree
      module_three/
        build_file.xml
        src/
          # prod source directory tree
          # test source directory tree
```



이렇게 하면 적어도 릴리스를 나타내는 하나의 브랜치를 만들 수 있습니다(버그가 제거됨에 따라 체리픽으로).

다른 릴리스 주기를 가지고 있더라도, 여전히 이런 식으로 트렁크를 설계할 수 있습니다. 단지 테스트되고 배포되는 모듈로 축소할 수 있고, 그렇지 않은 것들은 건너뛸 수 있는 빌드 시스템을 가져야 합니다. [모노레포](/monorepos/)와 [확장 축소 모노레포](/expanding-contracting-monorepos/)를 참조하세요.

### 메인라인

메인라인은 트렁크 기반 개발과 정반대입니다 - 이렇게 하지 마세요.

메인라인은 ClearCase 구현을 위해 추진된 브랜치 모델입니다. 이는 트렁크 기반 개발이 반대하는 주요 브랜치 모델입니다. 메인라인은 영원히 지속될 브랜치입니다&#10033;. 여기서 브랜치들이 형성되어 팀들이 개발 작업을 수행합니다. 그 작업이 완료되면 해당 브랜치에서 릴리스가 발생할 수 있고, 메인라인으로의 **큰** 병합이 있습니다. 릴리스로 가는 과정에서 브랜치가 동결될 수 있습니다.

메인라인의 의도는 다음과 같습니다:

![](mainline1.png)
([key](/key/))

버그가 필연적으로 발생할 때:

![](mainline2.png)
([key](/key/))

버그 수정이 있을 때마다 그 후에 메인라인으로의 병합이 있어야 합니다. 이 수정된 브랜치 다이어그램에는 '틀린' 것이 없지만, 최악의 경우 브랜치/병합 시나리오가 무엇인지 추측할 수 있어야 합니다. 추측할 수 없다면:

![](mainline3.png)
([key](/key/))

**위의 경우 병합들**

1. 릴리스 1.1 팀이 릴리스 1.0 팀에게 브랜치를 만들기 전에 무언가를 메인라인으로 일찍(그리고 불완전하게) 가져오도록 설득
1. 릴리스 1.1 팀이 명백한 완료 시 릴리스 1.0 작업을 병합
1. 릴리스 1.0 팀이 릴리스 후 버그 수정을 메인라인으로 다시 병합하고, 1.0 브랜치가 이제 진정으로 죽을 수 있기를 기대
1. 릴리스 1.2 팀이 릴리스 1.1 팀에게 브랜치를 만들기 전에 무언가를 메인라인으로 일찍(그리고 불완전하게) 가져오도록 설득
1. 릴리스 1.1 팀이 #3을 받기 위해 메인라인에서 병합
1. 릴리스 1.2 팀이 명백한 완료 시 릴리스 1.1 작업을 병합
1. 릴리스 1.1 팀이 릴리스 후 버그 수정을 메인라인으로 다시 병합하고, 1.0 브랜치가 이제 진정으로 죽을 수 있기를 기대
1. 릴리스 1.2 팀이 #7을 받기 위해 메인라인에서 병합

이 모든 것들은 계획된 "연속적 릴리스의 연속적 개발"에 대한 타협입니다. 많은 경우, 특히 개발자 수가 증가할 때 더 나빠집니다.

트렁크 기반 개발과 비교하여 주목할 점은, 메인라인 브랜치 모델을 사용하는 팀들은 어떤 이유로든 체리픽 병합을 거의 하지 않는다는 것입니다. 대신 "아직 병합되지 않은 모든 것을 병합"하는 종류의 병합을 수행합니다. 최소한 그들이 사용하는 VCS는 "병합 지점 추적"을 가져야 합니다. 상위 수준에서는 "기록만" 병합과 그 후에도 일반 병합을 포함해야 합니다.

&#10033; '메인라인'을 선택하는 회사들은 시들어 죽는다고 우리는 주장하므로, 영원은 없습니다.

#### 병합

릴리스 후에 코드는 메인라인으로 대량으로 다시 병합될 것입니다. 이러한 병합은 어렵고 길 수 있습니다. 팀이 프로젝트 중간에 메인라인에서 **병합을 가져왔을** 수도 있습니다. 또한 팀이 프로젝트 중간에 메인라인으로 **병합을 푸시했을** 수도 있습니다.

#### 얼마나 많은 브랜치?

우리는 방금 두 브랜치 모델 - 메인라인과 프로젝트 브랜치를 설명했습니다. 해당 애플리케이션이 한 번에 하나 이상의 프로젝트를 진행 중일 수 있습니다. 이는 하나 이상의 프로젝트 브랜치를 의미하며, 이는 더 많은 중간 병합에 대한 압력을 만들고, 결과적으로 더 큰 병합 어려움을 만듭니다.

#### 항상 릴리스 준비가 되어 있는가?

절대 아닙니다! 계획된 작업이 완료되어야 하고, 언제 그럴지 추정치가 안내해야 합니다. 결함이 제거되어야 하고, 공식적인 테스트 단계가 시작되어야 합니다. 여기서 우리는 첫 번째 브랜치 다이어그램을 가져와서 빨강, 주황, 녹색을 덧씌워서 알려진 빌드 실패, 자동화된 테스트가 숨겨진 결함을 잡지 못할 빌드 통과, 그리고 라이브로 갈 수 있는 녹색을 보여줍니다. 적어도 CI 파이프라인에서 자동화된 테스트가 누락되거나 비효과적인 최악의 수행에 대해서는:

![](mainline4.png)
([key](/key/))

### 캐스케이드

캐스케이드는 트렁크 기반 개발과 호환되지 않습니다 - 이렇게 하지 마세요.

아이디어는 각 릴리스가 자체 브랜치를 가지고 각 릴리스 팀이 '업스트림' 브랜치에서 매일 병합한다는 것입니다. 물론 CI 서버가 업스트림에 대해 빌드가 녹색이라고 말하는 경우에만 그렇게 합니다.

![](cascade1.png)
([key](/key/))

이 모델에서는 동시에 처리되는 릴리스가 많을수록 문제가 복합적으로 발생합니다. 업스트림의 나비 효과는 다운스트림의 병합 불가능성 쓰나미입니다. 다운스트림 병합이 건너뛰어지거나 포기되기 시작합니다. 또는 병합은 작동하지만 코드가 올바르지 않아서 브랜치 내에서 수정이 일어나는데, 이는 업스트림에 적용되지 않습니다. 현실은 다음과 같습니다(다시 오버레이된 파손):

![](cascade2.png)
([key](/key/))

기억하세요, 이 모델에서 병합은 절대 체리픽이 아닙니다 - 아직 병합되지 않은 모든 것의 일괄 처리입니다(또는 더 관리하기 쉽게 만들기 위해 선택된 커밋 번호까지).

물론 더 큰 조직만이 [연속적 릴리스의 동시 개발](/concurrent-development-of-consecutive-releases/)에 대해 걱정해야 하고, 많은 사람들이 애플리케이션이 어차피 너무 크다고 주장할 것입니다(그리고 마이크로서비스가 해결책이라고).

## 브랜치 모델의 CI (반)증명

아이디어가 하나 있습니다. 브랜치 모델에 관계없이 모든 브랜치에 집중하도록 CI 서버를 구성하세요. 특히 커밋별 빌드를 수행하고, [게임 체인저](/game-changers/index.html#snap-ci-s-per-commit-speculative-mergeability-analysis-2013)에서 설명된 추측적 병합 분석을 수행하세요.

모든 곳에서 모든 것이 녹색이라면, 항상 릴리스 준비가 된 위치에 있는 것이지만, 이 CI 서버 열정에 대해 빨간색 대신 녹색을 보게 될 팀은 매우 적을 것입니다

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">31 Aug 2011, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://scottchacon.com/2011/08/31/github-flow.html">GitHub Flow</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">04 Dec 2013, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2013/12/04/what_is_your_branching_model/">What is Your Branching Model?</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">05 Apr 2013, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2013/04/05/what-is-trunk-based-development/">What is Trunk-Based Development?</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">19 Mar 2013, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2013/03/19/cost-of-unmerge/">The Cost of Unmerge</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">15 Oct 2015, InfoQ Interview</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.infoq.com/news/2015/10/branching-continuous-integration">More Feature Branching Means Less Continuous Integration</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">03 May 2015, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://endoflineblog.com/gitflow-considered-harmful">GitFlow considered harmful</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">08 Jan 2016, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://dan.bodar.com/2016/01/08/gitflow-hmmmm/">GITFLOW HMMMM</a></td>
        </tr>
    </table>
</div>

