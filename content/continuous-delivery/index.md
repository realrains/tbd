---
date: 2016-07-01T20:10:46+01:00
title: 지속적 전달 (CD)
weight: 71
---

지속적 전달은 지속적 통합(CI) 사용을 확장하여 검증된 빌드를 QA 또는 UAT 환경에 자동으로 재배포하는 관행입니다. 배포의 바운스 시간이 충분히 빠르다면, 공유 트렁크에 착지하는 모든 커밋에 대해 이를 수행할 수 있습니다. 방사형 표시기의 파이프라인 뷰는 다음과 같이 됩니다:

![](pipelines2.png)

Jez Humble과 Dave Farley의 [같은 이름의 베스트셀러 책](/publications/index.html#continuous-delivery-july-27-2010)은 전체 개발팀 개선 어젠다가 있는 많은 회사들을 위한 '행군 명령'을 자세히 설명합니다.

{{< warning title="트렁크 기반 개발 위의 레이어" >}}
지속적 전달은 트렁크 기반 개발 위에 있는 관행으로서 광범위하고 다면적인 주제입니다. 이 웹사이트와 특히 이 페이지는 그것을 제대로 다루지 못할 것입니다. `ContinuousDelivery.com`{{< ext url="https://continuousdelivery.com" >}}으로 가서 "린 실험"이 CD의 일부이며 트렁크 기반 개발의 관심사는 아니라는 점을 이해하시기 바랍니다.
{{< /warning >}}

## 지속적 배포

**프로덕션까지 자동으로 푸시; 모든 커밋마다 가능**

이는 '지속적 전달'의 확장이지만, 배포는 프로덕션으로 이루어집니다. Netflix, Etsy, GitHub와 같은 특정 유형의 스타트업들은 각 커밋마다 주요 애플리케이션을 프로덕션에 배포합니다. 고객이 돈을 잃을 수 있는 애플리케이션/서비스를 보유한 회사들은 *프로덕션으로 호스 분사*할 가능성이 훨씬 낮습니다.

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">2010, Jez Humble's Continuous Delivery portal</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://continuousdelivery.com/">ContinuousDelivery.com</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">5 Jan 2015, TheGuardian newspaper on their CD</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.theguardian.com/info/developer-blog/2015/jan/05/delivering-continuous-delivery-continuously">Delivering Continuous Delivery, continuously</a></td>
        </tr>
    </table>
</div>



