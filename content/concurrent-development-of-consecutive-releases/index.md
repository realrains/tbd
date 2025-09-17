---
date: 2016-07-05T20:10:46+01:00
title: 연속 릴리스의 동시 개발
weight: 75
---

## Concurrent Development?

귀하의 회사는 정기적인 주기로 라이브 환경에 배포하는 애플리케이션에 주요 기능들이 지속적으로 추가되기를 원합니다.
훌륭한 익스트림 프로그래머로서, 연속적인 릴리스를 순차적으로 개발하는 것이 최선이라는 것을 알고 있습니다.
하지만 각 주요 기능을 완성하는 데 필요한 노력과 시간이 충분히 커서 여러 프로젝트 팀이 해당 계획을 위해 협력해야 합니다.
이러한 팀 중 일부는 동일한 코드베이스 내에서 작업하고, 일부는 애플리케이션이 네트워크를 통해 호출할 종속 서비스일 수 있습니다.
모든 것이 동일한 노력을 요구하는 것은 아니지만, 비즈니스는 날짜를 포함한 특정 출시 일정을 원하며 18개월 전에도 그것을 계획할 수 있습니다.
그들이 매우 구체적인 이유는 사용자 커뮤니티(직원, 클라이언트, 고객 또는 일반 대중)에 미치는 영향이 있기 때문입니다.
주도하는 부서에는 교육, 마케팅, 재무 등이 포함될 수 있습니다.

## Oops?

여러분이 갖게 된 것은 무작위적인 나쁜 소식 이벤트들로부터 재앙이 탄생할 완벽한 설정입니다.
소프트웨어 개발에서 일어날 수 있고 실제로 일어나는 일들입니다.

또는 어떤 것이 50% 과소평가되었고 그것이 빨리가 아니라 늦게 깨달아질 수도 있습니다.
회사가 문제를 해결하려고 인력을 투입하지 않았다고 가정할 때, 모든 후속 릴리스도 연기되어야 할까요?
우리 모두는 Fred Brooks의 인월의 신화{{< ext url="https://books.google.com/books/about/The_Mythical_Man_Month_Anniversary_Editi.html?id=Yq35BY5Fk3gC" >}}와
Edward Yourdon의 데스 마치{{< ext url="https://books.google.com/books/about/Death_March.html?id=FdAZUX9H_gAC" >}}를 알고 있습니다.

## Reorder Releases?

한 가지 설득력 있는 답은 릴리스 순서를 변경하는 것입니다. 비즈니스에게는 영향을 받는 직원, 클라이언트, 고객 또는
일반 대중을 고려한 마케팅/교육 관련 재계획과 문제가 필요하더라도 이것이 안도감을 줄 수 있습니다.

## Un-merge?

문제는 이미 병합된 내용에 따라 개발 팀이 선택적 언머지나 주석 처리 광란에 직면해야 할 수 있다는 것입니다.
다른 브랜칭 모델들은 서로 다른 병합 영향을 가지며 병합 행위에 대한 열정 측면에서 이르거나 늦습니다.
그 자체로 비즈니스에 방해가 되는데, 재조정과 새로운 불안감 때문에 추가 지연을 두려워하고 아마도 목격하기 때문입니다.

## Flags, abstractions, and pipelines

팀이 트렁크 기반 개발, [Feature Flags](/feature-flags/), 추상화 기반 플러그 가능한 컴포넌트([Branch by Abstraction](/branch-by-abstraction/)과 크게 다르지 않은)를
제도화했다면, 릴리스 순서를 재조정하고 개발 팀의 처리량에 작은 영향만 미칠 수 있는 완벽한 위치에 있습니다.

### Case study

2012년 한 항공사의 실제 사례 연구에서, 계획된 릴리스 개발 후반에 파트너가 실제로는 그 날짜를 맞출 수 없다고 말했습니다.
그들 쪽의 통합 준비가 되지 않을 예정이었습니다. 항공사는 코드 완성 상태였지만 이제 릴리스 순서를 재조정해야 했습니다.
개발 팀의 관리진은 혼란을 정리하는 동안 일부 다운타임을 우려했습니다. 해당 팀은 새로운 기능 조합을 보여주기 위해
플래그/토글을 전환한 새로운 CI 파이프라인을 구축할 수 있었습니다.
새로운 CI 파이프라인은 그들이 이미 명령줄 빌드에서 본 것을 확인해 주었는데, 자동화된 테스트에서 실패가 있었고
(그리고 페이지의 무언가가 어쨌든 완전히 올바르게 보이지 않았습니다). 몇 가지 빠른 수정 후에, 개발 팀은
항공사 관리진에게 릴리스들이 합리적으로 어떤 순서로든 일어날 수 있다고 확신시켰습니다.

트렁크 기반 개발, [Feature Flags](/feature-flags/), [Branch by Abstraction](/branch-by-abstraction/)을 선택하는 것은
더 큰 일정 변경 비용에 대한 **헤징 전략**이라고 할 수 있습니다.

{{< warning title="Consecutive development of consecutive releases is by far superior!" >}}
모든 고처리량 익스트림 프로그래밍 팀은 다음 릴리스 가능한 작업 조각에 대한 팀 작업을 시작하기 전에 릴리스를 완료하고 출시하는 것이
연속적인 릴리스의 동시 개발을 시도하는 것보다 훨씬 낫다고 말할 것입니다. 물론 일부 팀원들(PM, BA, 기술 리드)은
개발과 QA 자동화를 위한 모든 것이 적시에 준비되도록 하기 위해 몇 주 앞을 내다보지만, 개발 팀의 대부분은
이전 릴리스가 프로덕션에 푸시된 후에만 새로운 릴리스 작업을 선택할 것입니다.
{{< /warning >}} 


# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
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
            <td style="padding: 2px" valign="top">14 Jul 2013, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2013/07/14/legacy-application-strangulation-case-studies/">Legacy Application Strangulation: Case Studies</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">10 Oct 2014, Conference Talk</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.perforce.com/resources/trunk-based-development-enterprise">Trunk-Based Development in the Enterprise - Its Relevance and Economics</a></td>
        </tr>
    </table>
</div>



