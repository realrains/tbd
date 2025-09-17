---
date: 2016-05-03T19:56:50+01:00
title: 추상화를 통한 브랜치
weight: 53
---

추상화를 통한 브랜치(Branch by Abstraction)는 트렁크에서 '완료하는 데 시간이 오래 걸리는' 변경을 수행하는 정형화된 기법입니다. 개발자(또는 개발자 쌍)가 완료하는 데 5일이 걸릴 변경 사항이 있다고 가정해봅시다. 이를 위해 브랜치를 만들어야 한다는 압박이 쉽게 있을 수 있습니다 - 완료되기 전까지(그리고 어딘가에 다시 병합되기 전까지) 일정 기간 동안 불안정할 수 있는 곳입니다.

완료하는 데 시간이 더 오래 걸리게 하는 코딩 활동의 반복적인 측면이 있을 수 있습니다. 어쨌든, 그 변경은 시간이 많이 걸리고, 복잡하며, 개발팀의 다른 모든 사람에게 불안정하거나 혼란을 주는 것으로 예측되었습니다.

**Rules:**
 
1. '완료하는 데 시간이 오래 걸리는' 변경의 대상이 되는 코드에 이미 많은 개발자들이 의존하고 있으며, 우리는 그들이 어떤 식으로든 느려지는 것을 원하지 않습니다.
2. 공유 저장소에 푸시된 어떤 커밋도 라이브 배포 능력을 위험에 빠뜨려서는 안 됩니다.

## Ideal steps

간단히 하기 위해, '교체될' 코드와 '도입될' 코드가 있다고 가정해봅시다.

1. 교체될 코드 주변에 추상화를 도입하고, 모든 사람이 볼 수 있도록 커밋합니다. 필요하다면 여러 커밋이 필요할 수 있습니다. 이 중 어느 것도 빌드를 깨뜨려서는 안 되며, 모든 것이 순서대로 그리고 완료되는 대로 공유 저장소에 푸시될 수 있습니다.
2. 도입될 코드를 위한 추상화의 두 번째 구현을 작성하고 커밋하되, 다른 개발자들이 아직 의존하지 않도록 트렁크 내에서 '꺼진' 상태로 둘 수 있습니다. 필요하다면 위와 같이 여러 커밋이 필요할 수 있습니다. #1의 추상화도 때때로 조정될 수 있지만, 같은 규칙을 따라야 합니다 - 빌드를 깨뜨리지 마세요.
3. 나머지 팀을 위해 소프트웨어의 'off' 스위치를 'on'으로 전환하고, 그것을 커밋/푸시합니다.
4. 교체될 구현을 제거합니다
5. 추상화를 제거합니다

바라건대, 여러분의 팀이 체크아웃 세트에서 복잡한 리팩터링을 수행할 수 있는 IDE를 사용하여, 각각 이후에 빌드를 실행하는 것이 리팩터링의 평범한 검증이 되기를 바랍니다.

## Contrived example

자동차의 바퀴가 업그레이드되는 것에 대해 이야기해봅시다. 소프트웨어 엔지니어링은 기존 건설과는 전혀 다르다는 것을 절대 잊어서는 안 되며, 우리는 그것을 강조하고 싶습니다. 적어도, 생산라인에 대해 이야기하지 않는 기존 건설과는 전혀 다릅니다.

### Rules

1. 정비사들은 동시에 내장재, 엔진 등을 작업할 수 있어야 합니다.
2. 모든 변경 후에 자동차는 운전 가능해야 합니다. 

### Steps

모든 단계는 자동차를 다시 지면으로 내리기 전에 잭/리프트/경사로에 올려진 상태에서 효율적으로 수행됩니다.

1. 한 바퀴를 제거하여 바퀴처럼 보이는 컨테이너(축 주위로 회전하고 무게를 견딜 수 있는)에 넣고 자동차에 교체합니다. 운전하면 이 바퀴는 다른 세 바퀴와 정확히 같은 기능을 합니다.
2. 바퀴 같은 컨테이너가 정확히 같은 물리적 공간 내에서(마법적으로) 두 번째 더 나은/원하는/대안 바퀴를 얻습니다. 자동차 내부에 바퀴 선택을 편리하게 전환할 수 있는 스위치가 추가됩니다 - 아마도 엔진이 시작되기 전에만 가능할 것입니다.
3. 같은 두 작업(#1과 #2)이 다른 세 바퀴에서 수행됩니다. 또는 #1을 네 번 수행한 다음 #2를 네 번 수행할 수도 있습니다. 정비사의 경험이 어느 것이 가장 효율적인지 안내할 것입니다.
4. 새 바퀴가 더 낫다고 결정한 후, 오래된 바퀴들을 바퀴 같은 컨테이너에서 제거하고 재활용을 위해 보냅니다.
5. 바퀴 같은 컨테이너도 새 바퀴에서 제거됩니다. 하나씩 또는 네 개 모두 동시에 제거할 수 있습니다.

어떤 단계에서든 잭/리프트/경사로에서 내려졌을 때, 자동차는 운전될 수 있었습니다('라이브 배포 준비' 은유).

![](cars.png)

위에서 '잭'이라고 말한 이유는 그것이 실제 생활에서 정비사들이 사용하는 것이기 때문입니다. 하지만 소프트웨어는 중력의 법칙이나 실제 건설의 많은 비용을 따르지 않습니다. IDE를 장갑으로 사용하면, 한 손가락으로 3D 공간에서 자동차의 위치를 바꿔 바퀴를 쉽게 교체할 수 있습니다.

## Software example

문서화된 사례는 ThoughtWorks의 Go CI-daemon입니다. 그들은 팀원들의 개발 활동을 늦추지 않으면서(규칙 1), 라이브 배포 능력을 위험에 빠뜨리지 않으면서(규칙 2) 객체 관계 매핑 라이브러리(지속성을 위한)를 변경했습니다.

여러 가지 이유로 "iBatis"에서 "Hibernate"로 가는 것이 그들의 계획이었습니다.

They:

1. iBatis를 직접 사용하는 클래스/컴포넌트 주변에 추상화를 도입하고, iBatis를 간접적으로 참조하는 모든 클래스/컴포넌트가 대신 추상화를 참조하도록 변경했습니다.
2. 추상화의 두 번째 구현을 작성하여 코드베이스에 Hibernate를 도입하고, 필요한 곳에서 추상화를 조정했습니다.
3. 모든 팀원에게 Hibernate를 켜는 작은 커밋을 했습니다.
4. iBatis를 제거한 다음, 추상화와 on/off 구/신 스위치를 제거했습니다.

실제로는 단위 테스트가 모킹할 수 있는 또 다른 이음새의 가능성 때문에 이익을 얻을 수 있다면 추상화를 그대로 둘 수 있습니다.

## Secondary benefits

### Cheaply pause and resume 'migrations'

기존에서 새로운 것으로의 마이그레이션은 일시 중지되었다가 나중에 자연스럽게 재개될 수 있습니다. 이는 빌드가 두 번째, 불완전한 구현을 보호하기 때문입니다. 추상화와 1에서 2 사이 어딘가의 구현을 객체 코드로 바꾸는 컴파일 단계 때문에 그렇게 합니다. 두 대안에 대한 단위 테스트가 있다면 더욱 그렇습니다.

실제 브랜치에서는 일시 중지된 이니셔티브의 자연스러운 재시작이 불가능합니다. 이니셔티브가 일시 중지된 이후 경과된 시간을 고려할 때 재시작에는 지수적 비용이 있을 수 있습니다. 
 
일시 중지와 재개는 무한한 자금이 없는 기업 개발 조직에서 훨씬 더 가능성이 높습니다. 
 
### Cancellation of a project is still cheap
 
포기하는 경우, 실제 장기 실행 기능 브랜치를 삭제하는 것이 더 저렴하지만, 추상화를 통한 브랜치 *것*을 삭제하는 것은 점진적으로만 더 비쌉니다. 
 
## Not a panacea
 
추상화를 통한 브랜치는 모든 '변경' 상황에 적합하지 않습니다. 
 
한 가지는 오래된 API와 이전 릴리스를 짧은 기간 이상 지원해야 하는 경우입니다. 즉, 의존적인 고객(또는 분리된 클라이언트 앱)이 자신의 업그레이드 시점을 선택할 수 있는 경우입니다.
 
몇 년 전 KDE 팀은 릴리스 5.0 전략을 고민하고 있었고, 이전에 했던 실수를 하지 않기 위해 4.0의 변경과 병행하기를 원했습니다{{< ext url="http://tech.slashdot.org/story/11/08/07/2128222/KDE-Frameworks-50-In-Development" >}}. TODO: 다시 확인.

## Dedicated website for this procedure
  
2018년 초, 이 개념을 더 자세히 탐구하기 위해 추상화를 통한 브랜치 웹사이트가 만들어졌습니다{{< ext url="https://www.branchbyabstraction.com" >}}.
 
## History
 
팀들은 이름을 얻기 훨씬 전부터 추상화를 통한 브랜치를 사용했습니다(Stacy Curl이 2007년에 명명), 하지만 첫 번째 구현이 언제였는지는 알려지지 않았습니다. BbA 채택 이전에는 팀들이 크고 길고 파괴적인 변경을 위해 브랜치를 **만들어야 했거나**, 엄청난 양의 안무로 해야 했습니다: "모든 사람, 지금 일주일 휴가를 가세요".
 
추상화를 통한 브랜치 기법을 통해, 트렁크 기반 개발이 다중 브랜치 모델을 위해 일시적으로 또는 영구적으로 포기될 가능성이 줄어들었습니다.
 
# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">26 Apr 2007, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/blog/branch_by_abstraction.html">Introducing Branch by Abstraction</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">05 May 2011, ContinuousDelivery.com article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://continuousdelivery.com/2011/05/make-large-scale-changes-incrementally-with-branch-by-abstraction/">Make Large Scale Changes Incrementally with Branch By Abstraction</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">21 Jun 2013, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://www.slideshare.net/cb372/branching-strategies">Branching Strategies: Feature Branches vs Branch by Abstraction</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">14 Oct 2013, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://www.alwaysagileconsulting.com/articles/application-pattern-verify-branch-by-abstraction">Application Pattern: Verify Branch By Abstraction</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">07 Jan 2014, MartinFowler.com article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://martinfowler.com/bliki/BranchByAbstraction.html">BranchByAbstraction</a></td>
        </tr>
    </table>
</div>
