from house_price.workflow import run_analysis


if __name__ == "__main__":
    metrics = run_analysis()
    print("Da hoan thanh phan tich va huan luyen mo hinh.")
    print(f"MAE: {metrics['mae']}")
    print(f"RMSE: {metrics['rmse']}")
    print("Cac tep ket qua da duoc luu trong thu muc outputs/.")
