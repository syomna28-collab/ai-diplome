import logging
def clean_data(rows):
    clean_rows=[]

    for row in rows:
        try:
            branch=row["branch"].strip()
            product=row["product"].strip()
            qty=int(row["qty"])
            price=float(row["price"])
            if price<=0 or qty<=0:
             raise ValueError("price less than 0")
            clean_rows.append({
                "branch":branch,
                "product":product,
                "qty":qty,
                "price":price
                })  
        except(ValueError,TypeError,KeyError)as error:
            logging.warning("Skipping sales record %s: %s", row, error)

    return clean_rows


def calculations(clean_rows):
   total=0
   branch_total={}
   product_total={}
   for row in clean_rows:
      revenue=row["qty"]*row["price"]
      total+=revenue

      branch=row["branch"]
      branch_total[branch]=branch_total.get(branch, 0)+revenue 

      product=row["product"]
      product_total[product]=product_total.get(product,0)+revenue   

   avg_sale=total/len(clean_rows)
  
   top_product=sorted(product_total.items(),key=lambda item:item[1],reverse=True)[:3]
   return branch_total , product_total , avg_sale, total,top_product
         
         
   
      
            
        