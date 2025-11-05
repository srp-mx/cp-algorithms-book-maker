#!/usr/bin/env python3
from pathlib import Path

INDEX_FILE = Path("latex/index.tex")

PREAMBLE = r"""
\documentclass[8pt,letterpaper,oneside]{extbook}

% TODO: ver que onda con esto
\newcommand{\passthrough}[1]{#1}

\let\youreallyshouldnotuseover\over


\usepackage{fontspec}
% Main fonts with wide Unicode coverage
\setmainfont{TeX Gyre Pagella}[Renderer=HarfBuzz, Ligatures=TeX,
    FallbackFonts={Noto Serif}]
\setsansfont{TeX Gyre Heros}[FallbackFonts={Noto Sans}]
\setmonofont{FiraCode Nerd Font Mono}[Scale=MatchLowercase]

\usepackage{listings}
\usepackage{xcolor}

% Define colors
\definecolor{codebg}{rgb}{0.95,0.95,0.95}
\definecolor{codeframe}{rgb}{0.8,0.8,0.8}
\definecolor{keyword}{rgb}{0.0,0.0,0.6}
\definecolor{string}{rgb}{0.58,0.0,0.0}
\definecolor{comment}{rgb}{0.25,0.5,0.35}

% Configure listings for C++
\lstset{
  language=C++,
  backgroundcolor=\color{codebg},
  frame=single,
  rulecolor=\color{codeframe},
  basicstyle=\ttfamily\footnotesize, % code font size
  keywordstyle=\color{keyword}\bfseries,
  stringstyle=\color{string},
  commentstyle=\color{comment}\itshape,
  showstringspaces=false,
  breaklines=true,
  tabsize=2,
  numbers=left,
  numberstyle=\tiny\color{gray},
  stepnumber=1,
  numbersep=8pt,
  captionpos=b,
  literate={'}{{'}}1 % treat apostrophe literally
}

\usepackage{amssymb,amsmath}
\usepackage{upquote}
\usepackage{microtype}
\UseMicrotypeSet[protrusion]{basicmath} % disable protrusion for tt fonts
\usepackage[english]{babel}

% Pandoc-style code highlighting
\usepackage{color}
\usepackage{fancyvrb}
\newcommand{\VerbBar}{|}
\newcommand{\VERB}{\Verb[commandchars=\\\{\}]}
% Make all verbatim/code footnotesize
\fvset{fontsize=\footnotesize}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{commandchars=\\\{\},fontsize=\footnotesize}
\newenvironment{Shaded}{}{}
\newcommand{\KeywordTok}[1]{\textcolor[rgb]{0.00,0.44,0.13}{\textbf{#1}}}
\newcommand{\DataTypeTok}[1]{\textcolor[rgb]{0.56,0.13,0.00}{#1}}
\newcommand{\DecValTok}[1]{\textcolor[rgb]{0.25,0.63,0.44}{#1}}
\newcommand{\BaseNTok}[1]{\textcolor[rgb]{0.25,0.63,0.44}{#1}}
\newcommand{\FloatTok}[1]{\textcolor[rgb]{0.25,0.63,0.44}{#1}}
\newcommand{\ConstantTok}[1]{\textcolor[rgb]{0.53,0.00,0.00}{#1}}
\newcommand{\CharTok}[1]{\textcolor[rgb]{0.25,0.44,0.63}{#1}}
\newcommand{\SpecialCharTok}[1]{\textcolor[rgb]{0.25,0.44,0.63}{#1}}
\newcommand{\StringTok}[1]{\textcolor[rgb]{0.25,0.44,0.63}{#1}}
\newcommand{\VerbatimStringTok}[1]{\textcolor[rgb]{0.25,0.44,0.63}{#1}}
\newcommand{\SpecialStringTok}[1]{\textcolor[rgb]{0.73,0.40,0.53}{#1}}
\newcommand{\ImportTok}[1]{#1}
\newcommand{\CommentTok}[1]{\textcolor[rgb]{0.38,0.63,0.69}{\textit{#1}}}
\newcommand{\DocumentationTok}[1]{\textcolor[rgb]{0.73,0.13,0.13}{\textit{#1}}}
\newcommand{\AnnotationTok}[1]{\textcolor[rgb]{0.38,0.63,0.69}{\textbf{\textit{#1}}}}
\newcommand{\CommentVarTok}[1]{\textcolor[rgb]{0.38,0.63,0.69}{\textbf{\textit{#1}}}}
\newcommand{\OtherTok}[1]{\textcolor[rgb]{0.00,0.44,0.13}{#1}}
\newcommand{\FunctionTok}[1]{\textcolor[rgb]{0.02,0.16,0.49}{#1}}
\newcommand{\VariableTok}[1]{\textcolor[rgb]{0.10,0.09,0.49}{#1}}
\newcommand{\ControlFlowTok}[1]{\textcolor[rgb]{0.00,0.44,0.13}{\textbf{#1}}}
\newcommand{\OperatorTok}[1]{\textcolor[rgb]{0.40,0.40,0.40}{#1}}
\newcommand{\BuiltInTok}[1]{#1}
\newcommand{\ExtensionTok}[1]{#1}
\newcommand{\PreprocessorTok}[1]{\textcolor[rgb]{0.74,0.48,0.00}{#1}}
\newcommand{\AttributeTok}[1]{\textcolor[rgb]{0.49,0.56,0.16}{#1}}
\newcommand{\RegionMarkerTok}[1]{#1}
\newcommand{\InformationTok}[1]{\textcolor[rgb]{0.38,0.63,0.69}{\textbf{\textit{#1}}}}
\newcommand{\WarningTok}[1]{\textcolor[rgb]{0.38,0.63,0.69}{\textbf{\textit{#1}}}}
\newcommand{\AlertTok}[1]{\textcolor[rgb]{1.00,0.00,0.00}{\textbf{#1}}}
\newcommand{\ErrorTok}[1]{\textcolor[rgb]{1.00,0.00,0.00}{\textbf{#1}}}
\newcommand{\NormalTok}[1]{#1}

\usepackage{graphicx,grffile,svg}
\graphicspath{{../img/}{../img_static/}}
\usepackage{float}
\usepackage{longtable} % multi-page tables
\usepackage{array}     % column modifiers
\usepackage{calc}      % arithmetic in column widths
\usepackage{booktabs}  % \toprule, \midrule, \bottomrule

% Pandoc image bounding macro (needed for Pandoc-generated .tex)
\newcommand{\pandocbounded}[1]{#1}

%%%

\usepackage{parskip}

% Compact settings
\setlength{\emergencystretch}{3em}  % prevent overfull lines
\linespread{0.97}                   % slightly tighter line spacing
\AtBeginDocument{\small}            % reduce overall font size
\providecommand{\tightlist}{%
  \setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}

% Clearpage after sections
\usepackage{titlesec}
\newcommand{\sectionbreak}{\clearpage}

% Hyperref setup
\PassOptionsToPackage{hyphens}{url} % url is loaded by hyperref
\usepackage[unicode=true]{hyperref}
\PassOptionsToPackage{usenames,dvipsnames}{color} % color is loaded by hyperref
\hypersetup{
            colorlinks=true,
            linkcolor=[rgb]{0.1,0.1,1},
            citecolor=[rgb]{0.1,0.1,1},
            urlcolor=[rgb]{0.1,0.1,1},
            breaklinks=true}
\urlstyle{same}

% Figure placement
\makeatletter
\def\fps@figure{H}
\makeatother

% Page geometry (letter, compact but usable)
\makeatletter
\if@twoside
    % book layout, different margins for odd and even
    \usepackage[letterpaper,top=0.9in,bottom=0.9in,outer=1.0in,inner=0.8in,headheight=14pt]{geometry}
\else
    % screen layout, symmetric margins
    \usepackage[letterpaper,top=0.9in,bottom=0.9in,left=0.9in,right=0.9in,headheight=14pt]{geometry}
\fi
\makeatother

% Center figures while preserving optional args
\let\oldincludegraphics\includegraphics
\renewcommand{\includegraphics}[2][]{%
  \begin{center}%
    \oldincludegraphics[#1]{#2}%
  \end{center}%
}

% Figure sizing (slightly tighter to reduce overflow)
\makeatletter
\def\ScaleIfNeeded{%
  \ifdim0.6\Gin@nat@width>0.95\linewidth
    0.95\linewidth
  \else
    0.6\Gin@nat@width
  \fi
}
\makeatother
\setkeys{Gin}{width=\ScaleIfNeeded,keepaspectratio}

% MathJax compatibility
\def\lt{<}
\def\gt{>}

% Store part title and suppress page numbers
\let\Oldpart\part
\newcommand\parttitle{}
\renewcommand\part[1]{\Oldpart{#1}\thispagestyle{empty}\renewcommand{\parttitle}{#1}}

% Header setup
\usepackage{fancyhdr}
\usepackage{changepage}
\strictpagecheck
\pagestyle{fancy}

\makeatletter
\if@twoside
    % Main header
    \fancyhf{}
    \fancyhead[RE]{\footnotesize\textsc{\rightmark}}
    \fancyhead[LO]{\footnotesize\textsc{\parttitle,~~Chapter \thechapter.\ \leftmark}}
    \fancyhead[LE,RO]{\footnotesize\thepage}
    % Plain header
    \fancypagestyle{plain}{%
    \fancyhf{}
    \fancyhead[LE,RO]{\footnotesize\thepage}
    \renewcommand{\headrulewidth}{0pt}
    \renewcommand{\footrulewidth}{0pt}}
\else
    % Main header
    \fancyhf{}
    \fancyhead[L]{\footnotesize\textsc{\checkoddpage\ifoddpage{\rightmark}\else{\parttitle,~~Chapter \thechapter.\ \leftmark}\fi}}
    \fancyhead[R]{\footnotesize\thepage}
    % Plain header
    \fancypagestyle{plain}{%
    \fancyhf{}
    \fancyhead[R]{\footnotesize\thepage}
    \renewcommand{\headrulewidth}{0pt}
    \renewcommand{\footrulewidth}{0pt}}
\fi
\makeatother

\renewcommand\chaptermark[1]{\markboth{#1}{}} 
\renewcommand\sectionmark[1]{\markright{\thesection.\ #1}}

% Make empty pages empty
\usepackage{emptypage}

\usepackage{titling}

\title{\textsc{{\Huge Algorithms} \\ {\Large translations and community additions}}}
\author{
    Maxim ``e-maxx'' Ivanov (\href{http://e-maxx.ru/}{e-maxx.ru}) \\
    Various contributors (\href{https://github.com/e-maxx-eng/e-maxx-eng}{e-maxx-eng})}
\date{\today{} \\
Data from \url{https://github.com/cp-algorithms/cp-algorithms} \\
PDF converter based on \url{https://github.com/algmyr/e-maxx-eng-book} \\
PDF converter by ``Momazos FC''}

\usepackage{etoc}
\usepackage{multicol}
\setlength{\columnsep}{1cm}

\begin{document}

% --- Title page (unchanged) ---
\pagenumbering{gobble}
\pagestyle{empty}
\begin{titlepage}
    \centering
    \vspace*{2cm}
    {\fontsize{60}{70}\selectfont\bfseries\scshape \thetitle\par}
    \vspace{1cm}
    {\Large \theauthor\par}
    \vspace{1cm}
    \includegraphics[width=3in]{team_logo.jpg}
    \vspace{1cm}
    {\large \thedate\par}
\end{titlepage}
\cleardoublepage


% --- Table of Contents ---
\pagenumbering{roman}
\setcounter{tocdepth}{4}
\setcounter{secnumdepth}{0}

% Wrap TOC in three columns
\etocsettocstyle{\begin{multicols}{3}\raggedright}{\end{multicols}}

% Section entries (each on its own line)
\etocsetstyle{section}
  {\noindent\bfseries}
  {}
  {\etocname\dotfill\etocpage\par\vspace{0.2em}}
  {}

% Subsection entries (slightly indented, smaller font)
\etocsetstyle{subsection}
  {\noindent\hangindent=1em\hangafter=1\small}
  {}
  {\textbullet\ \etocname\dotfill\etocpage\par\vspace{0.1em}}
  {}

% Subsubsection entries (more indent, tiny font)
\etocsetstyle{subsubsection}
  {\noindent\hangindent=2em\hangafter=1\scriptsize}
  {}
  {– \etocname\dotfill\etocpage\par\vspace{0.1em}}
  {}

% Include subsections and subsubsections in the TOC
\etocsettocdepth{subsubsection}

% Title above the TOC
\renewcommand{\etocaftertitlehook}{%
  \vspace{-1em}\centering\Large\bfseries Table of Contents\vspace{0.5em}\par
}

% --- Print the actual TOC ---
\tableofcontents
\cleardoublepage

% Content has normal numbering and has headers
\pagenumbering{arabic}
\pagestyle{fancy}
"""

POSTAMBLE = r"""
\end{document}
"""

def main():
    if not INDEX_FILE.exists():
        print(f"⚠️ {INDEX_FILE} not found")
        return

    content = INDEX_FILE.read_text(encoding="utf-8")

    if "\\documentclass" in content and "\\begin{document}" in content:
        print("⏭ index.tex already has a preamble, leaving as is.")
        return

    new_content = PREAMBLE + "\n" + content.strip() + "\n" + POSTAMBLE
    INDEX_FILE.write_text(new_content, encoding="utf-8")
    print(f"✅ Wrapped {INDEX_FILE} with LaTeX preamble, Pandoc macros, and document environment.")

if __name__ == "__main__":
    main()
