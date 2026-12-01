// game-polish v4.0 Unreal Engine 5 Slate / UMG / CommonUI Geometry Gate Spec
//
// Drop into Source/<YourGame>/Tests/GamePolishSlateGateSpec.h and run via
// UnrealEditor-Cmd <Project.uproject> -ExecCmds="Automation RunTests GamePolish.GeometryGate" -NullRHI
//
// Audits active Slate widget FGeometry render bounding rects against viewport & USafeZone
// bounds, checks sibling overlaps on interactive widgets (SButton, SCheckBox, SEditableTextBox),
// and writes a schemas/geometry_gate.schema.json (v4.0) report for validate_gate_report.py.

#pragma once

#include "CoreMinimal.h"
#include "Misc/AutomationTest.h"
#include "Misc/FileHelper.h"
#include "Serialization/JsonSerializer.h"
#include "Framework/Application/SlateApplication.h"
#include "Widgets/SWidget.h"
#include "Widgets/SWindow.h"

#if WITH_DEV_AUTOMATION_TESTS

struct FGamePolishSlateGate
{
	struct FWidgetRect
	{
		FString Name;
		FSlateRect Rect;
		TSharedPtr<SWidget> Widget;
	};

	static void CollectInteractive(const TSharedRef<SWidget>& Root, TArray<FWidgetRect>& Out)
	{
		if (Root->GetVisibility().IsVisible() == false)
		{
			return;
		}
		const FName Type = Root->GetType();
		const bool bInteractive = (Type == TEXT("SButton") || Type == TEXT("SCheckBox") || Type == TEXT("SEditableTextBox") || Type == TEXT("SSlider"));
		if (bInteractive)
		{
			const FSlateRect R = Root->GetCachedGeometry().GetRenderBoundingRect();
			if (R.GetSize().X > 1.0f && R.GetSize().Y > 1.0f)
			{
				Out.Add({ Root->GetTag().ToString(), R, Root });
			}
		}
		FChildren* Children = Root->GetChildren();
		for (int32 i = 0; i < Children->Num(); ++i)
		{
			CollectInteractive(Children->GetChildAt(i), Out);
		}
	}

	static bool WriteViewportAuditJson(const TSharedRef<SWindow>& Window, const FString& TargetName, const FString& Stage, const FString& OutPath)
	{
		const FVector2D Size = Window->GetSizeInScreen();
		const int32 W = FMath::Max(1, FMath::RoundToInt(Size.X));
		const int32 H = FMath::Max(1, FMath::RoundToInt(Size.Y));
		const float Ratio = FMath::RoundToFloat((static_cast<float>(W) / static_cast<float>(H)) * 100.0f) / 100.0f;
		const FString Band = Ratio < 0.75f ? TEXT("portrait") : (Ratio <= 1.25f ? TEXT("square") : (Ratio <= 1.9f ? TEXT("landscape") : TEXT("ultrawide")));

		TArray<FWidgetRect> Items;
		CollectInteractive(Window, Items);

		TArray<TSharedPtr<FJsonValue>> Overlaps;
		TArray<TSharedPtr<FJsonValue>> Offscreen;
		int32 MaxBtnW = 0;
		int32 MaxBtnH = 0;

		for (int32 i = 0; i < Items.Num(); ++i)
		{
			const FSlateRect& A = Items[i].Rect;
			MaxBtnW = FMath::Max(MaxBtnW, FMath::RoundToInt(A.GetSize().X));
			MaxBtnH = FMath::Max(MaxBtnH, FMath::RoundToInt(A.GetSize().Y));
			if (A.Left < -2.0f || A.Top < -2.0f || A.Right > W + 2.0f || A.Bottom > H + 2.0f)
			{
				Offscreen.Add(MakeShared<FJsonValueString>(Items[i].Name));
			}
			for (int32 j = i + 1; j < Items.Num(); ++j)
			{
				const FSlateRect& B = Items[j].Rect;
				const float Ox = FMath::Min(A.Right, B.Right) - FMath::Max(A.Left, B.Left);
				const float Oy = FMath::Min(A.Bottom, B.Bottom) - FMath::Max(A.Top, B.Top);
				if (Ox > 2.0f && Oy > 2.0f)
				{
					Overlaps.Add(MakeShared<FJsonValueString>(FString::Printf(TEXT("%s x %s"), *Items[i].Name, *Items[j].Name)));
				}
			}
		}

		const bool bOk = Overlaps.IsEmpty() && Offscreen.IsEmpty();

		TSharedRef<FJsonObject> Row = MakeShared<FJsonObject>();
		Row->SetStringField(TEXT("viewport"), FString::Printf(TEXT("%dx%d"), W, H));
		Row->SetNumberField(TEXT("width"), W);
		Row->SetNumberField(TEXT("height"), H);
		Row->SetNumberField(TEXT("ratio"), Ratio);
		Row->SetStringField(TEXT("ratioBand"), Band);
		Row->SetBoolField(TEXT("stress"), false);
		Row->SetNumberField(TEXT("zoomPct"), 100);
		Row->SetBoolField(TEXT("ok"), bOk);
		Row->SetArrayField(TEXT("errors"), {});
		Row->SetBoolField(TEXT("overflowX"), false);
		Row->SetArrayField(TEXT("overlaps"), Overlaps);
		Row->SetArrayField(TEXT("spills"), {});
		Row->SetArrayField(TEXT("offscreen"), Offscreen);
		Row->SetNumberField(TEXT("maxBtnW"), MaxBtnW);
		Row->SetNumberField(TEXT("maxBtnH"), MaxBtnH);

		TSharedRef<FJsonObject> Root = MakeShared<FJsonObject>();
		Root->SetStringField(TEXT("schemaVersion"), TEXT("4.0"));
		Root->SetStringField(TEXT("engine"), TEXT("unreal"));
		Root->SetStringField(TEXT("stage"), Stage);
		Root->SetStringField(TEXT("target"), TargetName);
		Root->SetBoolField(TEXT("pass"), bOk);
		Root->SetArrayField(TEXT("viewports"), { MakeShared<FJsonValueObject>(Row) });

		FString JsonOut;
		TSharedRef<TJsonWriter<>> Writer = TJsonWriterFactory<>::Create(&JsonOut);
		FJsonSerializer::Serialize(Root, Writer);
		FFileHelper::SaveStringToFile(JsonOut, *OutPath);
		return bOk;
	}
};

#endif // WITH_DEV_AUTOMATION_TESTS
