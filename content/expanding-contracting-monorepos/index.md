---
date: 2016-11-02T20:08:11+01:00
title: 확장 축소 모노레포
weight: 112
---
 
모노레포 소스 제어 접근법(특히 소스 트리에 바이너리 종속성이 있는 경우)에서 어느 시점에서는 체크아웃이 로컬 워크스테이션의 하드 드라이브보다 클 수 있습니다. 또는 체크아웃이 하드 드라이브에 비해 너무 크지 않더라도 IDE에는 너무 많을 수 있으며, Vim/Emacs로 바꾸고 싶지 않을 것입니다. 또는 IDE가 문제가 아니라 경과 시간을 단축하기 위한 명령줄 인수에도 불구하고 로컬에서 빌드가 너무 많아서 문제가 될 수도 있습니다.

위의 모든 문제를 완화하기 위해 개발자 워크스테이션에서 체크아웃을 지능적으로 확장하거나 축소하는 방법이 있습니다.

## Gcheckout.sh

Google의 인하우스 DevOps는 개발자의 현재 의도에 필요하지 않은 소스 파일/패키지를 생략하도록 개발자 워크스테이션의 체크아웃을 수정하는 간단한 스크립팅을 사용합니다. 이 Blaze 관련 기술은 'gcheckout'이라는 셸 명령입니다. 이는 회사 전체 트렁크(모노레포)의 멀티기가바이트 HEAD 리비전과 개발자 자신의 워크스테이션 간의 매핑을 수정할 수 있습니다. 따라서 소스 제어 도구는 개발자가 일상 업무를 수행할 수 있도록 개발자 워크스테이션에서 모노레포의 **가장 작은 가능한 부분집합**을 유지합니다. Google과 업계에서는 이 일반적인 기능을 '스파스 체크아웃'이라고 합니다.

다양한 이유로 스파스 체크아웃을 더 크게 하거나 더 작게(또는 완전히 다르게) 수정하기 위해 언제든지 `gcheckout`을 실행할 수 있습니다. 이 모든 것은 더 큰 트렁크의 로컬 표현에 대한 작업입니다.

## 사용의 가정적인 예시

위에서 가정적인 애플리케이션을 사용하여 방향 그래프 빌드 시스템에 대한 두 가지 의도를 자세히 설명했습니다. 여기 하나 더 있습니다:

* `MyTeamsApplication`의 변경으로 인해 `TheORMweBothDependOn`을 변경해야 하므로 이제 이를 변경하고 싶다.

Google에서는 `TheORMweBothDependOn`을 유지 관리하는 팀(팀이 아닌 파트타임 위원회로 존재할 수 있음)의 백로그에 피드하는 대신, 해당 개발자가 직접 변경할 것입니다. 아마도 `MyTeamsApplication`에 대한 첫 번째 사용과 같은 커밋에서 그것을 만들었을 것입니다. 코드 리뷰 사이클에서(Google은 공통 코드 소유권을 실천함) `TheORMweBothDependOn`의 승인자들은 모든 변경사항을 함께 볼 것입니다. 더 큰 변경사항은 모두 원자적으로 승인되거나 거부됩니다(수정되어야 함).

따라서 우리 개발자는 `TheORMweBothDependOn`에 의존하는(아마도 다른 것들에 전이적으로 의존하는) `MyTeamsApplication`에서 작업하고 있었습니다. 이제 그 개발자는 `TheORMweBothDependOn`을 변경할 것이고 이는 `TheirApplication`에도 영향을 미칩니다. Blaze 관련 체크아웃 수정 기술인 'gcheckout'은 `TheirApplication`을 개발자의 체크아웃으로 가져오기 위해 확장을 수행합니다. 그 순간부터 업데이트/풀/동기화를 수행하는 개발자는 이 세 모듈에 대한 분 단위 변경사항을 가져올 것입니다. 무료로 빌드가 확장되어 `TheORMweBothDependOn` 변경사항이 `MyTeamsApplication`이나 `TheirApplication` 중 어느 것도 깨뜨리지 않도록 합니다.

### 디렉토리 구조와 작업 복사본

MyTeamsApplication+TheirApplication을 매개변수로 하여 `gcheckout`을 실행하면 다음과 같은 작업 복사본을 얻을 것입니다:

```txt
root/
  java/
    BUILD
    com/
      BUILD
      google/
        BUILD
        myteamsapplication/
          BUILD
          MyTeamsApplication.java  // and hundreds of other packages and source files
        theirapplication/
          BUILD
          TheirApplication.java  // and hundreds of other packages and source files
        theormwebothdependon/
          BUILD
          TheORMweBothDependOn.java  // and hundreds of other packages and source files
  java_test/
    BUILD
    com/
      BUILD
      google/
        BUILD
        myteamsapplication/
          BUILD
          MyTeamsApplicationTest.java  // and hundreds of other packages and source files
        theirapplication/
          BUILD
          TheirApplicationTest.java  // and hundreds of other packages and source files
        theormwebothdependon/
          BUILD
          TheORMweBothDependOnTest.java  // and hundreds of other packages and source files
```

MyTeamsApplication을 매개변수로 하여 `gcheckout`을 실행하면 다음과 같은 작업 복사본을 얻을 것입니다:

```txt
root/
  java/
    BUILD
    com/
      BUILD
      google/
        BUILD
        myteamsapplication/
          BUILD
          MyTeamsApplication.java  // and hundreds of other packages and source files
        theormwebothdependon/
          BUILD
          TheORMweBothDependOn.java  // and hundreds of other packages and source files
  java_test/
    BUILD
    com/
      BUILD
      google/
        BUILD
        myteamsapplication/
          BUILD
          MyTeamsApplicationTest.java  // and hundreds of other packages and source files
        theormwebothdependon/
          BUILD
          TheORMweBothDependOnTest.java  // and hundreds of other packages and source files
```

TheORMweBothDependOn을 매개변수로 하여 `gcheckout`을 실행하면 다음과 같은 작업 복사본을 얻을 것입니다:

```txt
root/
  java/
    BUILD
    com/
      BUILD
      google/
        BUILD
        theormwebothdependon/
          BUILD
          TheORMweBothDependOn.java  // and hundreds of other packages and source files
  java_test/
    BUILD
    com/
      BUILD
      google/
        BUILD
        theormwebothdependon/
          BUILD
          TheORMweBothDependOnTest.java  // and hundreds of other packages and source files
```

현재 목표에 맞게 작업 복사본을 확장하거나 축소하기 위해 `gcheckout`을 계속 다시 실행할 수 있습니다.

## 사용의 가정적인 예시 #2

우리는 [추상화에 의한 브랜치](/branch-by-abstraction/) 페이지에서 가정적인 예시로 '자동차의 바퀴 교체'를 사용했습니다. 여기서 다시 사용할 것입니다. 바퀴가 우리가 변경하고 싶은 것입니다. 'Wheel(s)'을 사용하는 다른 팀은 세그웨이(두 바퀴와 고토크 및 매우 반응이 빠른 모터를 통한 자체 균형)를 만들고 있습니다. 절차는 다음과 같습니다:

![](car_segway.png)

시작 위치는 'Wheel'을 사용하여(자동차용 4개, 세그웨이용 2개) 별도로 작업하는 두 팀입니다. 커밋이 발생하지 않은 상태에서 모든 사람을 위해 'Wheel'을 변경하는 엔지니어는 gcheckout(또는 그와 동등한 것)을 실행하여 IDE의 소스를 Car와 Segway(및 인하우스 종속성)의 합집합으로 수정합니다. 이것이 0단계로 표시됩니다. 이번에는 변경이 빠르고/쉽다고 가정해 봅시다(추상화에 의한 브랜치가 필요하지 않음). 1단계는 모든 사람을 위해 바퀴 구현을 변경하는 단일 커밋을 보여줍니다. 커밋/푸시 후 다시 실행하면 애플리케이션 중심 팀 체크아웃('Car' 또는 'Segway')을 보여줍니다.
 
## Git의 스파스 체크아웃

Git에는 이런 종류의 일을 정확히 촉진하는 '스파스 체크아웃' 기능이 있습니다. Subversion과 Mercurial도 마찬가지입니다. Perforce에는 거의 동일한 '클라이언트 사양' 기능이 있습니다. 자체 gcheckout 동등물을 원하는 팀은 스파스 체크아웃(또는 동등물) 주변에 일부 스크립팅을 가질 것입니다. 
 
### 오늘날 이런 식으로 Git 사용하기

1년에 한두 번 모노레포에서 '분할 히스토리' 조작을 기꺼이 수행한다면, Git은 오늘날 확장 가능하고 축소 가능한 모노레포 설정을 할 수 있습니다. 

## Perforce의 클라이언트 사양

Perforce에는 클라이언트 명령이나 UI를 통해 액세스되는 '클라이언트 사양'('뷰'라고도 함)이 있습니다. 다른 것들 중에서도, 이는 체크아웃이 브랜치 내에서 사용 가능한 디렉토리/파일의 부분집합이 되도록 허용합니다. 글로브된 포함 및 제외 목록이 형식입니다. 방향 그래프 기반 확장 가능/축소 가능한 체크아웃을 갖기 위해 이를 스크립트로 작성할 것입니다(Google이 2012년까지 했던 것처럼).

## PlasticSCM의 cloaked.conf

Perforce와 같지만 'cloaked.conf' 파일을 통해서입니다.

## Subversion의 스파스 체크아웃

Subversion에는 '스파스 체크아웃' 기능이 있습니다. 매핑을 생성하기 위해 다양한 디렉토리 수준에서 일련의 체크아웃 작업을 수행하므로 다른 것들보다 덜 원자적이거나 중앙에서 구성됩니다. 그들은 또한 작업 복사본의 재형성이 더 선언적인 방식으로 발생하도록 허용하는 'viewspec' 스크립트
{{< ext url="http://svn.apache.org/repos/asf/subversion/trunk/tools/client-side/svn-viewspec.py" >}}
를 만들었습니다.
