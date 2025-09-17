---
date: 2016-11-01T20:08:11+01:00
title: 모노레포
weight: 111
---

모노레포는 해당 조직이 모든 애플리케이션/서비스/라이브러리/프레임워크의 소스를 하나의 트렁크에 넣고 개발자들이 그 트렁크에서 원자적으로 함께 커밋하도록 강제하는 특정한 트렁크 기반 개발 구현입니다.

Google이 가장 유명한 모노레포를 가지고 있으며, 위의 내용과 더불어 팀들이 **이전에 빌드된 바이너리를 링크하는 대신 소스 수준에서 코드를 공유**하도록 강제합니다. 구체적으로, 그들은 자체 종속성에 대한 버전 번호가 없고 암묵적인 'HEAD'만 있습니다. 실제로 모든 것에 대한 동기화된 업그레이드 때문에, 모노레포로부터의 릴리스는 'HEAD'가 그들의 **실효적인** 버전 번호가 됨을 의미합니다. 서드파티 라이브러리(JUnit 같은)는 특정 버전 번호(4.11 같은)와 함께 저장소에 체크인되며, 모든 팀이 사용한다면 그 버전을 사용할 것입니다.

각 애플리케이션/서비스/라이브러리/프레임워크의 배포 및/또는 릴리스 주기는 팀의 구조, 방법론, 우선순위, 스토리 백로그 등과 마찬가지로 아마 다를 것입니다.

'모노레포'라는 이름은 10년 이상 된 이전에 이름이 없던 관행에 대한 새로운 이름입니다.

모노레포 구현은 몇 가지 주요 목표를 달성합니다:

* 빌드를 위해 **동일한** 소스 제어 저장소/브랜치에서, 그리고 동일한 업데이트/풀/동기화 작업으로 가능한 한 많은 서드파티 및 인하우스 종속성을 획득합니다.
* 동기화된 업그레이드를 통해 모든 팀이 서드파티 및 인하우스 종속성의 버전에 대해 합의를 유지하도록 합니다.

그리고 몇 가지 부차적 목표들:

* **원자적 커밋**을 통해 여러 모듈에 대한 변경을 허용합니다.
* (기존 코드에서) 새로운 공통 종속성의 추출을 원자적 커밋으로 달성할 수 있도록 합니다.
* 모든 개발자가 트렁크의 파일들의 HEAD 리비전에 집중하도록 강제합니다.
* 프로덕션 버그의 근본 원인을 향한 이분 탐색을 여러 (잠재적으로 다른) 모듈에서 동시에 수행할 수 있도록 합니다.

Google과 Facebook은 모노레포 설계에 맞는 단일 회사 전체 트렁크에서 개발을 기반으로 하는 가장 유명한 조직들입니다. Netflix와 Uber(iOS 애플리케이션)도 2017년에 그렇게 한다고 공개했습니다. 

{{< warning title="혼란스러운 디렉토리 레이아웃의 위험" >}}
Google의 혼재된 애플리케이션과 서비스들은 고도로 구조화되고 균일한 소스 트리 내에 위치합니다. 한 프로젝트 팀의 Java 개발자는 다른 팀의 애플리케이션이나 서비스의 디렉토리 구조를 즉시 인식할 수 있습니다. 이는 언어 간에도 마찬가지입니다. 디렉토리 레이아웃의 설계는 전역적으로 강제되어야 합니다. Buck과 Bazel이 프로덕션 및 테스트 코드에 대해 트리를 레이아웃하는 방식에서 이를 볼 수 있습니다. 전체 저장소의 디렉토리 구조를 개편할 수 없다면, 모노레포를 고려해서는 안 됩니다.
{{< /warning >}}

### 동기화된 배포?

모노레포에서 종속성이 업그레이드되었다고 해서 빌드 가능/릴리스 가능한 것의 동기화된 배포를 할 필요가 없다는 점을 주목하는 것이 정말 중요합니다. 확실한 것은 해당 애플리케이션/서비스의 다음 배포가 새로운 종속성을 포함할 것이라는 점입니다. "다음"은 여전히 해당 개발팀의 관심사입니다. 모노레포는 "무엇"이 릴리스될지만 말하고, "언제"는 말하지 않습니다. 

## 서드파티 종속성

모노레포 모델에서는 서드파티 바이너리도 소스 제어에 포함하려는 강한 욕구가 있습니다. 크기 때문에 관리할 수 없을 것이라고 생각할 수 있습니다. 커밋 히스토리 측면에서, Perforce와 Subversion은 테라바이트의 바이너리 파일 히스토리(또는 그 이상)를 개의치 않으며, Git-LFS가 만들어졌을 때 Git은 훨씬 더 나은 성능을 보였습니다. 수천 개의 세분화된 종속성의 HEAD 리비전이 워크스테이션에는 너무 많다고 여전히 느낄 수 있지만, 이는 [확장 축소 모노레포](/expanding-contracting-monorepos/)를 통해 관리할 수 있습니다.

참고: Python, Java, C++ 및 기타 SDK들은 개발자 워크스테이션에 일반적인 방식으로 설치되며, 소스 제어 저장소/브랜치에서 획득되지 않습니다.

## 인하우스 종속성

애플리케이션 팀이 다른 팀의 동료들이 만든 것에 의존할 수 있습니다. 예를 들어 객체 관계 매핑(ORM) 라이브러리가 있을 수 있습니다. 모노레포 팀들에게는 해당 ORM 기술의 바이너리가 아닌 소스에 의존하려는 강한 욕구가 있습니다. 여러 이유가 있지만, 주된 이유는 소스 제어 업데이트/풀/동기화가 라이브러리의 HEAD를 분 단위로 따라잡는 가장 효율적인 방법이기 때문입니다. 따라서 `MyTeamsApplication`과 `TheORMweDepOn`이 IDE의 소스 트리에 동시에 있어야 합니다. 마찬가지로, `TheORMweDepOn`에 의존하는 다른 팀도 그것과 `TheirApplication`을 동시에 체크아웃해야 합니다.

## 방향 그래프 빌드 시스템

모노레포를 촉진하기 위해서는 개별 개발자의 **현재** 빌드 의도에 필요하지 않은 빌드 가능한 것들/단계들을 생략할 수 있는 빌드 시스템을 갖는 것이 중요합니다.

방향 그래프 빌드 시스템의 일반적인 디렉토리 구조는 다음과 같습니다:

```
root/
  prod_code/
    build_file.xml
    (source files)
    a_directory/
      build_file
      (source files)
      another_directory/
        build_file.xml
        (source files)
    yet_another_directory/
      build_file.xml
      (source files)
  test_code/
    build_file.xml
    (source files)
    a_directory/
      build_file
      (source files)
      another_directory/
        build_file.xml
        (source files)
    yet_another_directory/
      build_file.xml
      (source files)
```

명백히, YAML, JSON, TOML 또는 커스텀 문법들이 빌드 파일에 대한 XML의 대안들입니다.

### 가정적인 예시

두 가지 예시:

* `MyTeamsApplication`의 사람 페이지에 방금 추가한 헤어 컬러 필드와 관련하여 영향을 받는 테스트를 로컬에서 실행하고 싶다
* `MyTeamsApplication`을 로컬에서 띄워서 사람 페이지에 방금 추가한 헤어 컬러 필드를 가지고 놀고 싶다

빌드 활동에서 불필요한 디렉토리/파일들을 생략하고 싶을 뿐만 아니라, 아마도 IDE에서도 그것들을 생략하고 싶을 것입니다.

### Facebook의 Buck과 Google의 Bazel

Google은 내부적으로 Blaze를 가지고 있습니다. Facebook의 전 Googlers들이 (새로운 친구들과 함께) 그것이 그리워서 Buck{{< ext url="https://buckbuild.com" >}}을 작성하고 오픈소스로 공개했습니다. 그 후 Google은 축소된 Blaze를 Bazel{{< ext url="https://bazel.build" >}}로 오픈소스로 공개했습니다. 이들은 큰 소스 트리를 컴파일/테스트/바이너리 만들기 방식으로 빠르게 부분집합으로 만들 수 있게 해주는 두 개(Blaze를 포함하면 세 개)의 방향 그래프 빌드 시스템입니다.

Buck과 Bazel이 달성하는 불필요한 컴파일/테스트 액션의 생략은 개발자 워크스테이션과 CI 인프라에서 똑같이 잘 작동합니다.

동료들의 최근 컴파일된 오브젝트 코드에 의존할 수 있는 능력도 있습니다. 증명 가능한 소스/종속성의 순열에 대한 최근 컴파일된 오브젝트 코드 말입니다. 그리고 그 코드는 허공에서 가져온 것입니다(TCP/IP 서브넷의 모든 머신에서 사용 가능한 LRU 캐시를 생각해보세요). 이는 프로덕션 및 테스트 코드의 컴파일 시간을 단축하기 위해 있습니다.

## 재귀적 빌드 시스템

Java의 Apache-Maven이 가장 널리 사용되는 예시입니다. 그 전신인 Ant도 또 다른 예시입니다. Maven은 Ant보다 더 많이 '바이너리 저장소'에서 서드파티 바이너리를 가져와서 로컬에 캐시합니다. Maven은 또한 엄격한 깊이 우선(그 다음 너비) 방식으로 트리를 순회합니다. 대부분의 재귀적 빌드 시스템은 모노레포의 상대 디렉토리에서 서드파티 종속성을 가져오도록 구성할 수 있습니다. VCS 제어 작업 복사본 외부의 바이너리 종속성 캐시가 더 일반적입니다.

재귀적 빌드 시스템의 일반적인 디렉토리 구조는 다음과 같습니다:

```
root/
  build_file.xml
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
  src/
    # prod source directory tree
    # test source directory tree
```

다시 말하지만, YAML, JSON, TOML 및 커스텀 문법들이 빌드 파일에 대한 XML의 대안들입니다.

재귀적 빌드 시스템은 대부분 빌드 유형을 선택할 수 있는 능력을 가지고 있습니다. 예를 들어 테스트만 실행하고 배포용 바이너리를 만들지 않는 'mvn test' 같은 것입니다.


## 다이아몬드 종속성 문제

두 앱이 종속성의 다른 버전을 필요로 할 때 무슨 일이 일어날까요?

소스가 같은 모노레포에 있는 인하우스 종속성의 경우, 증가된 기능을 처음 원했던 팀이 모든 팀을 위해 그것을 수행하여 모든 사람을 HEAD 리비전에 유지하기 때문에 이런 상황은 발생하지 않을 것입니다. 이 모델에서는 버전 번호의 개념이 사라집니다.

### 서드파티 종속성

서드파티 종속성의 경우, 같은 규칙이 적용되어 모든 사람이 동기화 단계로 업그레이드합니다. 물론 팀 B가 업그레이드하지 않을 실질적인 이유가 있고 팀 A가 고집한다면 문제가 발생할 수 있습니다. 깨진 하위 호환성이 한 가지 문제입니다.

2007년에 Google은 JUnit을 3.8.x에서 4.x로 업그레이드하려고 시도했지만 그들의 사용법 중 작은 비율에서 미묘한 하위 비호환성이 있어서 고전했습니다. 변경 세트가 매우 커졌고, 개발자들이 테스트를 추가하는 속도를 따라잡기 어려웠습니다.

동기화 단계 업그레이드를 하고 있기 때문에, 파일명에 버전 번호 없이 소스 제어에 체크인하므로 서드파티 종속성의 버전을 부차적으로만 기록합니다. 즉, JUnit은 `third_party/java_testing/junit.jar`로 들어갑니다.

## 이념의 충돌

위에서 우리는 **방향 그래프**와 **재귀적** 빌드 시스템을 대조했습니다. 전자는 확장 가능/축소 가능한 체크아웃 기술과 자연스럽게 호환됩니다. 후자는 반드시 그런 것은 아닙니다.

### Maven

Maven 같은 재귀적 빌드 시스템은 빌드되어야 할 모듈의 전방 선언을 가지고 있습니다:

```xml
<modules>
  <module>moduleone</module>
  <module>moduletwo</module>
</modules>
```

하지만 현재 이러한 빌드 기술들은 gcheckout 같은 것이 제어할 수 있는 변경 가능한 체크아웃을 따라갈 능력이 없습니다.

빌드가 작동하려면 `moduleone`과 `moduletwo` 디렉토리가 존재해야 합니다. 확장 가능/축소 가능한 모노레포의 아이디어는 빌드 가능한 것들의 트리가 **명시적으로 선언된** 것이 아니라 **계산되거나 연산된** 것이라는 점입니다. 이를 제공하기 위해서는 다음과 같이 Maven에 기능이 추가되어야 합니다:

```xml
<modules>
  <calculate/> <!--or--> <search/>
</modules>
```

또는 "해킹"해서 모든 확장이나 축소 후에 pom.xml 파일을 다시 작성할 수 있습니다{{< ext url="http://paulhammant.com/2017/01/27/maven-in-a-google-style-monorepo/" >}}.

## 모노레포 대신 여러 저장소를 사용하기로 결정한다면

이 경우, 저장소 분리는 별도의 배포 주기를 가진 애플리케이션과 서비스보다 **더 세분화되어서는 안 됩니다**.

전통적으로 마이크로서비스를 사용할 때 결과는 정확히 그런 경우입니다: 배포 가능한 마이크로서비스가 자체 저장소에 있는 것입니다. 수백 개의 마이크로서비스가 같은 모노레포에 있을 수 없는 이유는 없지만, 마이크로서비스 커뮤니티에서는 마이크로서비스당 하나의 저장소가 관례입니다.

그렇긴 하지만, Googlers들은 두 세계의 장점을 제공하기 위해 Android Repo{{< ext url="https://source.android.com/setup/develop/repo" >}}를 만들었습니다. 이 기술은 코드 리뷰를 위해 Gerrit과 함께 작동합니다. 그리고 Git-Repo{{< ext url="https://github.com/wavecomp/git-repo" >}}라는 포크가 있는데, 이는 추가적인 Git 워크플로우 기능을 가지고 있습니다.

마지막으로, Microsoft는 레거시 VCS 선택과 브랜치 모델에서 벗어나는 움직임에서 VFS For Git{{< ext url="https://github.com/microsoft/VFSForGit" >}}을 만들었는데, 이는 Git의 동일한 규모 문제들 중 많은 것을 해결한다고 주장합니다.

# References elsewhere

<a id="showHideRefs" href="javascript:toggleRefs();">show references</a>

<div>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">09 Apr 2013, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2013/04/09/scaling-trunk-based-development/">Scaling Trunk-Based Development</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">06 May 2013, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2013/05/06/googles-scaled-trunk-based-development/">Google's Scaled Trunk-Based Development</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">06 Jan 2014, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2014/01/06/googlers-subset-their-trunk/">Googlers Subset their Trunk</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">08 Jan 2014, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2014/01/08/googles-vs-facebooks-trunk-based-development/">Google's vs Facebook's Trunk-Based Development</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">10 Apr 2014, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2014/04/10/cd-the-price-of-admission/">Continuous Delivery: The price of admission..</a></td>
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
            <td style="padding: 2px" valign="top">18 May 2015, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://danluu.com/monorepo/">Advantages of monolithic version control</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">20 May 2015, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2015/05/20/turning-bazel-back-into-blaze-for-monorepo-nirvana/">Turning Bazel back into Blaze for monorepo nirvana</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">27 Jan 2017, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="http://paulhammant.com/2017/01/27/maven-in-a-google-style-monorepo/">Maven In A Google Style Monorepo</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">6 Mar 2017, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://eng.uber.com/ios-monorepo/">Faster Together: Uber Engineering’s iOS Monorepo</a></td>
        </tr>
    </table>
    <table style="border: 0; box-shadow: none">
        <tr>
            <td style="padding: 2px" valign="top">27 Apr 2017, Blog entry</td>
        </tr>
        <tr>
            <td style="border-top: 0px; padding: 2px" valign="top"><a href="https://medium.com/netflix-techblog/towards-true-continuous-integration-distributed-repositories-and-dependencies-2a2e3108c051">Towards true continuous integration: distributed repositories and dependencies</a></td>
        </tr>
    </table>
</div>
