---
date: 2016-04-01T20:08:11+01:00
title: 기능 플래그
weight: 41
---

기능 플래그(Feature Flags)는 애플리케이션이나 서비스의 기능을 크고 결정적인 방식으로 제어하는 전통적인 방법입니다. 

### An Example

명령줄에서 실행되는 `main` 메서드나 함수를 가진 애플리케이션이나 서비스가 있다고 가정해 봅시다. 기능 플래그는 명령줄 인수로 전달되는 `--withOneClickPurchase`가 될 수 있습니다. 이는 앱에서 Amazon의 특허받은 원클릭 구매 경험과 관련된 코드 라인을 활성화할 수 있습니다. 해당 명령줄 인수가 없으면 애플리케이션은 장바구니 컴포넌트와 함께 실행됩니다. 적어도 개발자들이 해당 애플리케이션을 그런 식으로 코딩했습니다. '원클릭 구매'와 '장바구니' 대안은 프로젝트와 관련된 비즈니스 담당자들이 사용하는 언어와도 같을 것입니다. 플래그가 반드시 암묵적으로 a/b 또는 신규/기존일 필요는 없고, 추가적일 수 있다는 점에서 복잡해집니다. 우리의 경우 `--allowUsersToUseShoppingCartInsteadOfOneClick` 기능도 있을 수 있습니다. 플래그는 추가적일 수 있습니다.

{{< note title="Flags Are Toggles" >}}
업계의 권위자인 Martin Fowler은 이 기법을 'Feature Toggles'라고 부르며, 기초적인 정의를 작성했습니다(아래 참고자료 참조). 하지만 Feature Flags가 업계에서 더 널리 사용되므로, 우리는 그 용어를 사용하겠습니다.
{{< /note >}}

## Granularity

플래그가 컴포넌트의 UI와 같은 큰 것을 제어할 수도 있습니다. 위의 경우에서 `OneClickPurchasing`과 `ShoppingCart`가 컴포넌트의 이름이라고 할 수 있습니다. 플래그의 세분성이 훨씬 작을 수도 있습니다 - 예를 들어 미국인들은 화씨 온도를 보고 싶어하고 다른 국적의 사람들은 섭씨 온도를 선호한다고 해봅시다. 우리는 `--temp=F`와 `--temp=C` 플래그를 가질 수 있습니다. 재미로 개발자들은 `--temp=K`(켈빈)도 추가했습니다.

## Implementation

`OneClickPurchasing`과 `ShoppingCart` 대안의 경우, `PurchasingCompleting` 추상화가 생성될 수 있습니다. 그런 다음 코드로 제어되는 가장 원시적인 부팅 지점에서 `--withOneClickPurchase` 플래그가 작동합니다:

Java, by hand:

```java
if args.contains("--withOneClickPurchase") {
  purchasingCompleting = new OneClickPurchasing();
}
```

Java Dependency Injection via config:

```java
bootContainer.addComponent(classFromName(config.get("purchasingCompleting")));
```

플래그 의도(또는 모든 구성)를 런타임에 전달하는 방법은 훨씬 더 많습니다. 가능하다면 경로 선택이 이루어지는 코드에서 if/else 조건을 피하고 싶을 것입니다. 따라서 우리는 추상화를 강조합니다.

## Continuous Integration pipelines

CI가 플래그의 합리적으로 예상되는 순열을 보호하도록 하는 것이 중요합니다. 이는 애플리케이션이나 서비스를 시작한 후 발생하는 테스트도 적응 가능해야 하고 해당 플래그 순열에 대해 의미 있는 것을 테스트해야 한다는 뜻입니다. 또한 CI 파이프라인 측면에서 단위 테스트 **이후** 각 의미 있는 플래그 순열에 대해 팬아웃이 있다는 뜻입니다. 투박한 동등한 방법은 각 의미 있는 플래그 순열에 대해 전체 CI 파이프라인을 병렬로 실행하는 것입니다. 이는 트랭크의 각 커밋이 하나 이상의 빌드를 시작한다는 것을 의미합니다 - 탄력적 인프라에서 실행되기를 바랍니다.

## Runtime switchable

때로는 앱 시작 시 설정된 플래그만으로는 충분하지 않습니다. 온라인으로 항공편 티켓을 판매하는 항공사라고 가정해 봅시다. 파트너와 함께 자동차 렌탈도 할 수 있습니다 - 예를 들어 'Really Cool Rental Cars'(RCRC)라고 합시다. 파트너나 그들의 가동/중단 상태에 대한 연결은 여러분의 통제 밖이므로, 재시작 없이 작동하는 소프트웨어 스위치를 원할 수 있습니다. 이를 통해 "RCRC 파트너 예약"을 켜거나 끌 수 있고, 특정 'Runbook' 조건이 충족되면 24시간 지원팀이 이를 전환할 수 있도록 합니다. 이 경우 Hertz, Avis, Enterprise 등이 항공편 도착 시간에 해당 공항의 옵션 중에 여전히 있다면 최종 사용자는 알아차리지 못할 수 있습니다.

런타임 전환 가능한 플래그의 핵심은 상태가 지속되어야 한다는 것입니다. 애플리케이션이나 서비스를 재시작해도 해당 플래그 선택이 기본값으로 돌아가지 않아야 하며, 이전 선택을 유지해야 합니다. 수평적으로 확장된 형제 프로세스 클러스터의 여러 노드에 플래그가 침투해야 한다는 필요성을 생각하면 복잡해집니다. 마지막의 경우, Consul{{< ext url="https://www.consul.io" >}}, Etcd{{< ext url="https://github.com/coreos/etcd" >}} (또는 이와 동등한 것)에 플래그 상태를 보관하는 것이 현대적인 방법입니다.

## Build Flags

빌드 플래그는 애플리케이션이나 서비스가 빌드되는 동안 영향을 미칩니다. `--withOneClickPurchase` 플래그와 관련하여 다시 말하면, 빌드가 적절한 플래그와 함께 호출되지 않았다면 애플리케이션은 런타임에 해당 기능을 가질 수 없을 것입니다.

## A/B testing and betas

꺼진 상태의 코드를 프로덕션에 푸시하면 일시적인 이유로 켤 수 있습니다 - 사용자의 일부가 의식적으로 또는 무의식적으로 시도해보기를 원할 때입니다. A/B 테스팅(마케팅 주도)은 런타임 플래그로 가능합니다. 그룹에 기능/특성의 베타 버전을 제공하는 것도 마찬가지입니다.

## Tech Debt - pitfall

플래그는 시간이 지나면서 코드베이스에 추가되고 개발팀이 새로운 비즈니스 결과물로 전환하면서 종종 잊혀집니다. 물론 토글 상태에 고정되었다는 것이 확실할 때까지 잠시 기다리고 싶을 것이고, 여기에 문제가 있습니다 - 토글이 그대로 남아 있어도 애플리케이션은 잘 작동하고, 비즈니스는 새로운 우선순위에만 관심을 갖습니다. 유일한 구원은 프로덕션에서 효과적으로 꺼진 코드를 포함하여 모든 것에 대한 단위 테스트가 있다는 사실입니다. 릴리스 한 달 후에 플래그(및 그것이 적용되는 코드)의 수정을 비즈니스가 허용하도록 노력해보세요. "삭제 검토" 날짜와 함께 프로젝트의 readme에 추가하는 것도 좋습니다.

## History

오늘날 우리가 알고 있는 기능 토글/플래그의 일부 역사적 전신들:  

- Unified Versioning through Feature Logic (Andreas Zeller and Gregor Snelting, 1996){{< ext url="http://www.cs.tufts.edu/~nr/cs257/archive/andreas-zeller/tr-96-01.pdf" >}} - white paper.
- Configuration Management with Version Sets: A Unified Software Versioning Model and its Applications (Andreas Zeller's, 1997){{< ext url="https://www.st.cs.uni-saarland.de/publications/files/zeller-thesis-1997.pdf" >}} - Ph.D. thesis.

경고도 있습니다: 

- "#ifdef considered harmful" (Henry Spencer and Geoff Collyer, 1992){{< ext url="http://www.literateprogramming.com/ifdefs.pdf" >}} - white paper.

Brad Appleton says:

<br><div style="padding-left: 45px; padding-right: 45px"><span style="font-size: 150%">&ldquo;</span>
기능 토글/플래그에 대해 제가 마음에 들지 않는 것은 의도한 대로 단기적이지 않게 되어서 Spencer와 Collyer의 유명한 논문을 다시 검토해야 하는 경우입니다. 재미있는 것은 기능 브랜치도 같은 방식으로 시작되었다는 것입니다. 처음 도입되었을 때는 매우 큰 기능을 사용하는 기능 팀을 위한 것이었고, 별도 브랜치의 목적은 너무 많은 사람들이 동시에 같은 브랜치에 커밋하려고 했기 때문입니다. 그래서 아이디어는 별도의 브랜치를 사용하고(규모를 위해) 팀들이 매일 또는 더 자주 팀 브랜치에 통합하되, 모든 기능 브랜치에 걸쳐 최소한 야간 통합을 하는 것이었습니다 [한숨].
</div>

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">29 Oct 2010, MartinFowler.com article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://martinfowler.com/bliki/FeatureToggle.html">Feature Toggle</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">30 May 2011, TechCrunch article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://techcrunch.com/2011/05/30/facebook-source-code">The Next 6 Months Worth Of Features Are In Facebook's Code Right Now, But We Can't See</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">19 Jun 2013, Slides from a talk</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://www.slideshare.net/cb372/branching-strategies">Branching Strategies: Feature Branches vs Branch by Abstraction</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">10 Oct 2014, Conference Talk</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://www.perforce.com/merge/2014-sessions/trunk-based-development-enterprise-its-relevance-economics">Trunk-Based Development in the Enterprise - Its Relevance and Economics</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">08 Feb 2016, MartinFowler.com article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://martinfowler.com/articles/feature-toggles.html">Feature Toggles</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">23 May 2017, DevOps.com article</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://devops.com/feature-branching-vs-feature-flags-whats-right-tool-job/">Feature Branching vs. Feature Flags: What’s the Right Tool for the Job?</a></td>
        </tr>
    </table>
    
</div>
