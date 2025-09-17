---
date: 2016-05-05T19:56:50+01:00
title: 릴리스를 위한 브랜치
weight: 55
---

{{< quote title="Branch: only when necessary, on incompatible policy, late, and instead of freeze" >}}
<span>&mdash; Laura Wingerd & Christopher Seiwald</span><br>
<span style="margin-left: 30px">(1998's High-Level SCM Best Practices white paper from Perforce)</span>
{{< /quote >}}

팀이 월별로 프로덕션 릴리스를 푸시한다면, 계획된 릴리스 사이에 버그 수정 릴리스도 푸시해야 할 것입니다. 이를 위해 트럭크 기반 개발 팀들은 적시 (just in time) 기준으로 - 릴리스 며칠 전에 릴리스 브랜치를 만드는 것이 일반적입니다. 개발자들이 여전히 전속력으로 트럭크에 커밋을 스트리밍하고 있기 때문에, 이것이 안정적인 장소가 됩니다.

호환되지 않는 정책(위의 Wingerd & Seiwald 참조)에 따르면, 릴리스 브랜치는 "지속적인 개발 작업을 받아서는 안 됩니다".

![](branch_for_release.png)
([key](/key/))

^ 트럭크, 2.5개의 릴리스 브랜치, 5개의 릴리스(계획된 2개, 계획되지 않은 3개), 그리고 2개의 체리픽 버그 수정

{{< note title="CD 팀은 릴리스 브랜치를 사용하지 않습니다" >}}
높은 처리량의 [지속적 전달](/continuous-delivery/) 팀은 이를 무시할 수 있습니다 - 프로덕션에 문제가 있다면, 롤포워드 전략을 선택하여 해결합니다. 즉, 버그 수정은 트럭크에서 이루어지고, 프로덕션으로의 릴리스도 트럭크에서 이루어집니다.
{{< /note >}}

## Who is committing where?

개발자들은 트럭크에 최고 처리량 속도로 커밋(녹색 점)하고 있으며, 브랜치 컷이나 릴리스가 임박해도 속도를 늦추거나 프리즈하지 않습니다. 개발자 그룹은 릴리스 브랜치에 커밋하지 **않습니다**(아래 참조).

![](branch_for_release2.png)
([key](/key/))

브랜치 컷 자체가 하나의 커밋입니다. Subversion과 Perforce는 기술적으로 여기서 더 큰 커밋을 가질 수 있지만, 오늘날 사용되는 모든 VCS 시스템은 히스토리/저장소에 미치는 영향과 생성에 걸리는 시간 측면에서 이 커밋을 '경량'으로 간주할 것입니다.

빨간 점은 우발적인 빌드 브레이크로, 곧바로 (어떻게든) 수정되었습니다.

## Late creation of release branches

일부 팀은 [트럭크의 태그에서 릴리스](/release-from-trunk/)하며 그 시점에 브랜치를 생성하지 않습니다. 이것 자체가 "릴리스를 위한 브랜치"와는 **다른 관행**입니다.

이런 팀들은 릴리스된 것에 대해 수정이 필요한 버그가 생길 때까지 기다린 후, 릴리스 태그에서 브랜치를 생성합니다(트럭크에서 다른 릴리스를 발행하지 않을 경우).

Brad Appleton은 많은 사람들이 브랜치를 **소급적으로** 생성할 수 있다는 것을 깨닫지 못한다고 지적합니다. 이는 "태그에서 릴리스" 후 버그가 발생한 경우나 포인트 릴리스를 위한 변경에서 여기서 활용됩니다.

## Fix production bugs on Trunk

트럭크 기반 개발 팀의 모범 사례는 트럭크에서 버그를 재현하고, 테스트와 함께 거기서 수정한 다음, CI 서버에서 검증되는 것을 확인하고, 그것을 릴리스 브랜치에 체리픽하여 릴리스 브랜치에 집중된 CI 서버에서도 검증되기를 기다리는 것입니다. 그렇습니다, 트럭크를 보호하는 CI 파이프라인이 활성 릴리스 브랜치들도 보호하도록 복제될 것입니다.

{{< warning title="체리픽은 일반적인 머지가 아닙니다" >}}
체리픽 머지는 특정 커밋(또는 커밋들)을 취해서 대상 브랜치에 머지합니다. 브랜치가 컷된 후에 발생했지만 그 이전에 일어난 하나 이상의 커밋들을 건너뜁니다. 모든 VCS 도구는 어떤 커밋이 머지되었고 어떤 것이 그렇지 않은지 추적하므로, 나중에 더 많은 체리픽을 할 수 있습니다.
{{< /warning >}}

### Cherry-picks from the trunk to branch ONLY

릴리스 브랜치에서 버그를 수정하여 트럭크로 체리픽할 것을 기대해서는 안 됩니다.
왜일까요? 급한 상황에서 그것을 잊을 수 있기 때문입니다. 잊는다는 것은 몇 주 후 프로덕션에서 회귀가 발생한다는 의미입니다(그리고 누군가가 해고될 수 있습니다). 이는 피곤한 개발자가 밤에 빨리 잠자리에 돌아가고 싶어서 문제를 수정하는 경우에 발생할 수 있습니다.

![](branch_for_release3.png)
([key](/key/))

트럭크 기반 개발을 위한 이 규칙은 트럭크 기반 개발의 다른 모든 것을 실천하는 팀 내에서도 받아들이기 어려운 상태로 남아있습니다. 하지만 단 한 번의 회귀만으로도 팀에 대한 정책 변경이 이루어집니다.

물론 때로는 트럭크에서 버그를 **절대적으로 재현할 수 없는** 경우가 있습니다. 그런 경우 위에서 언급한 모든 것에도 불구하고 반대 방향으로 해야 하지만, 회귀 위험을 도입했다는 것을 이해해야 합니다.

### Google's Rachel Potvin on Cherry picks

2015년 9월 @Scale 컨퍼런스에서 "Google이 수십억 줄의 코드를 단일 저장소에 저장하는 이유"라는 발표에서, 브랜치 다이어그램에서 체리픽을 묘사한 슬라이드가 있었습니다:

![](atscale.png)

The presenter, Rachel Potvin, said (14 mins in):

"그래서 Google에서는 트럭크 기반 개발이라고 불리는 것을 합니다. 중앙 집중식 저장소와 트럭크 기반 개발의 결합이 실제로 소스 코드 관리의 모놀리식 모델을 정의한다는 점을 언급해야 합니다. 트럭크 기반 개발이 우리에게 의미하는 것은 일반적으로 Piper 사용자들이 모두 HEAD 또는 코드베이스의 최신 버전의 단일 사본에서 작업한다는 것입니다. 개발자들이 Piper에 커밋할 때 그들의 변경사항은 다른 엔지니어들에게 즉시 보이고 사용 가능합니다. Google에서 개발을 위한 브랜칭은 극히 드물며, 트럭크 기반 개발은 부분적으로 장기간 유지되는 브랜치들을 조정해야 할 때 종종 발생하는 고통스러운 머지를 피할 수 있기 때문에 유익합니다. 그러나 브랜치는 릴리스에 사용됩니다. **따라서 릴리스 브랜치는 일반적으로 트럭크에서 개발되어 브랜치로 끌어온 선택적 수의 체리픽과 함께 트럭크의 스냅샷입니다**."'

체리픽 부분은 우리가 굵게 표시했습니다. 예리한 눈을 가진 독자들은 Rachel이 '드문' 이유로 트럭크가 아닌 다른 개발 브랜치를 암시한다는 것을 알 수 있을 것입니다. 우리는 건방지게 Google이 [추상화에 의한 브랜칭](/branch-by-abstraction/)에 대해 조금 더 배워야 한다고 제안할 수 있습니다.

### Merge Meister role

'체리픽'을 사용하여 트럭크에서 릴리스 브랜치로 커밋을 머지하는 과정은 팀의 단일 개발자의 역할입니다. 또는 익스트림 프로그래밍을 하고 있다면 개발자 페어입니다. 그렇다 하더라도 이는 파트타임 활동입니다. 개발자나 페어는 체리픽을 수행하기 전에 규칙 목록을 감시해야 할 것입니다. 어떤 비즈니스 담당자가 머지를 승인했는지와 같은 규칙들 말입니다. 아마도 이 역할은 매일 순환되어야 할 수도 있습니다.

일부 팀은 브랜치 컷 후 릴리스 브랜치에 무엇이 들어갔는지 감사하기 위해 위키를 업데이트하고, 일부는 이것이 본질적으로 중단적이고 승인의 감사 추적을 요구하기 때문에 티켓 시스템을 사용합니다.

## Patch releases

당신의 팀이 릴리스 브랜치에서 릴리스를 푸시했고, 이제 프로덕션에서 수정해야 할 버그가 있을 수 있습니다. 릴리스 주기가 적합하다면, 트럭크에서 릴리스 브랜치로 버그 수정을 체리픽하고 같은 브랜치에서 포인트 릴리스를 하는 것이 좋습니다.

### Tag instead of branch

가능하다면 트럭크의 태그에서 릴리스하는 것은 많은 팀에게 괜찮은 최적화입니다. 태그는 릴리스에 대해 번호를 매길 수 있고(예: v1.1.1), 브랜치는 완전히 피할 수 있습니다. 아마도 프로덕션에 버그가 있고 그 태그에서 소급적으로 브랜치가 생성된다면, 패치 릴리스(위 참조)가 거기서 일어날 수 있습니다.

## Release branch deletion

릴리스 브랜치는 릴리스 활동이 중단된 후 일정 시간이 지나면 삭제됩니다. 즉시가 아니라, 릴리스가 더 이상 프로덕션에 있지 않다는 것이 명확할 때입니다. 릴리스 브랜치는 트럭크로 다시 머지되지 **않습니다**.
이는 보통 후속 릴리스 브랜치들의 릴리스가 라이브되었을 때입니다. 이는 무해한 정리 활동입니다 - 모든 VCS 선택에서 브랜치는 쉽게 다시 복구될 수 있습니다. git에서는 댕글링 커밋이 가비지 컬렉션될 것이므로 릴리스 브랜치를 삭제하기 전에 릴리스된 커밋에서 태그를 생성해야 합니다.

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">1998, White Paper</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.perforce.com/sites/default/files/pdf/perforce-best-practices.pdf">High-level Best Practices in Software Configuration Management</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">2018, Edward Thompson on MSDN</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://blogs.msdn.microsoft.com/devops/2018/04/19/release-flow-how-we-do-branching-on-the-vsts-team/">Release Flow: How We Do Branching on the VSTS Team</a></td>
        </tr>
    </table>
</div>
