Name:           libplasma-sonic
Version:        6.5.3
Release:        1%{?dist}
Summary:        Foundational Plasma libraries for SonicDE

License:        LGPL-2.0-or-later
URL:            https://github.com/Sonic-DE/libplasma-sonic
Source0:        %{name}-%{version}.tar.gz

# Build requirements: OpenMandriva expects clang/llvm toolchain
BuildRequires:  cmake
BuildRequires:  ninja
BuildRequires:  clang
BuildRequires:  llvm

# Core Qt and KDE Frameworks needed for libplasma
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtdeclarative-devel
BuildRequires:  qt5-qtquickcontrols2-devel
BuildRequires:  kf5-kcoreaddons-devel
BuildRequires:  kf5-ki18n-devel
BuildRequires:  kf5-kconfig-devel
BuildRequires:  kf5-kpackage-devel
BuildRequires:  kf5-kio-devel
BuildRequires:  kf5-kservice-devel
BuildRequires:  kf5-kdeclarative-devel
BuildRequires:  kf5-kxmlgui-devel
BuildRequires:  kf5-kiconthemes-devel
BuildRequires:  kf5-kglobalaccel-devel
BuildRequires:  kf5-kactivities-devel

Requires:       qt5-qtbase
Requires:       kf5-kcoreaddons
Requires:       kf5-ki18n
Requires:       kf5-kconfig
Requires:       kf5-kpackage

%description
Foundational libraries, components, and tools of the SonicDE Plasma workspaces.
This package provides the Plasma library used by desktop shell and workspace
components, adapted for SonicDE.

%prep
%setup -q

%build
# Force clang/llvm as compiler
export CC=clang
export CXX=clang++
export LD=lld

%cmake \
  -DCMAKE_C_COMPILER=clang \
  -DCMAKE_CXX_COMPILER=clang++ \
  -DCMAKE_LINKER=lld \
  -GNinja

%cmake_build

%install
%cmake_install

%files
%license LICENSE*
%doc README.md
%{_libdir}/libplasma*.so.*
%{_includedir}/plasma/*
%{_datadir}/plasma/*
