---
date: 2016-07-08T20:08:11+01:00
title: 애플리케이션 스트랭글레이션
weight: 78
---

스트랭글레이션(Strangulation)은 애플리케이션이나 서비스에서 매우 큰 파괴적인 변경을 수행하되, 부분적으로 완료된 상태에서도
라이브 서비스 능력을 방해하지 않는 메커니즘입니다. Martin Fowler가 이 관행의 이름을 지었는데(아래 참고 자료 참조),
정글의 캐노피 레벨에서 햇빛을 빼앗기 위해 기존 나무를 기어오르는 교살 덩굴(strangler vines)에서 따온 것입니다.

핵심은 동일한 로직에 대해 기존 솔루션과 새로운 솔루션 사이의 호출을 라우팅하는 메커니즘을 갖는 것입니다.
예를 들어 항공사이고 첫 번째 온라인 구매 경험을 Perl로 작성했다고 가정해보겠습니다. 이제 'Elixir'와 그 웹 프레임워크인 'Phoenix'를
사용하고 싶어합니다.

스트랭글레이션은 Perl 앞에 배치했을 Apache 서버를 사용하여 HTTP 요청을 Erlang/Elixir/Phoenix로 **조건부로** 라우팅하는 것입니다.
첫 번째 완료된 마일스톤이 '로열티 계정 보기/편집'이라면 브라우저가 찾는 페이지의 URL을 기반으로 라우팅할 것입니다.
분명히 기존 Perl 앱과 새로운 Elixir 앱이 URL(과 쿠키)에 대해 합의하는 것이 핵심입니다. 동기화된 배포도 마찬가지입니다.

스트랭글레이션 과정의 어느 시점에서 Elixir를 Apache/Perl 앞에 두고 대신 트래픽이 그곳으로 떨어지도록 할 수 있습니다.
이것은 스트랭글레이션이 완료될 때 Perl의 마지막 코드 라인을 삭제하고 그 위임을 끊기 전의 잔존 상황입니다.

이것은 [Branch by Abstraction](/branch-by-abstraction/)과 어느 정도 관련이 있습니다. 스트랭글레이션은
호환되지 않는 언어들(동일한 프로세스에 있지 않음)을 위한 전략인 반면, Branch by Abstraction은 '시작'과 '목표' 언어가
동일하거나(예: Java -> Java) 호환되는(Java -> Scala) 경우입니다.

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">29 Jun 2004, MartinFowler.com article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.martinfowler.com/bliki/StranglerApplication.html">Application Strangulation</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">17 Jan 2006, Blog Entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://scottmark.wordpress.com/2006/01/17/great-architects-are-also-stranglers/">Great Architects Are Also Stranglers</a></td>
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
</div>
